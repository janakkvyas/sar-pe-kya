package com.familyfun.sarpekya.sensor

import com.familyfun.sarpekya.model.TiltSensitivity
import kotlin.math.abs
import kotlin.math.asin
import kotlin.math.sqrt

enum class TiltEvent {
    NONE,
    CORRECT,
    PASS,
}

enum class TiltArmState {
    WAIT_NEUTRAL,
    ARMED,
    LOCKED,
}

data class TiltSampleOutput(
    val event: TiltEvent,
    val tiltDegrees: Float,
    val armState: TiltArmState,
    val uprightProgress: Float,
    val isUprightReady: Boolean,
)

/**
 * Pure-Kotlin, deterministic accelerometer Z-axis tilt detector.
 *
 * Coordinate convention (phone held upright on forehead in landscape):
 * - z ≈ 0  => screen vertical facing family (~0°)
 * - z < 0  => screen tilted toward floor (negative degrees) => CORRECT
 * - z > 0  => screen tilted toward ceiling (positive degrees) => PASS
 *
 * Anti-false-trigger protections:
 * 1. Low-pass filter (time constant 120ms) with heavy attenuation on sudden jerks
 *    where acceleration magnitude deviates significantly from 1g (9.81 m/s²).
 * 2. Requires holding beyond the configured angle (default 55° Medium) for ~250ms.
 * 3. After each card triggers, locks out all tilts until explicitly reset and held
 *    back upright within the neutral band (±22°) for 300ms.
 */
class TiltDetector(
    private var sensitivity: TiltSensitivity = TiltSensitivity.MEDIUM,
    private val filterTimeConstantMs: Float = 120f,
    private val rearmNeutralHoldMs: Long = 300L,
    private val readyUprightHoldMs: Long = 1000L,
    private val readyNeutralBandDeg: Float = 24f,
) {
    private var initialized = false
    private var filteredX = 0f
    private var filteredY = 0f
    private var filteredZ = 0f
    private var lastTimestampMs = 0L

    var armState: TiltArmState = TiltArmState.WAIT_NEUTRAL
        private set

    var lastTiltDegrees: Float = 0f
        private set

    private var neutralAccumMs = 0L
    private var triggerAccumMs = 0L
    private var pendingDirection: TiltEvent = TiltEvent.NONE

    private var readyUprightAccumMs = 0L

    fun setSensitivity(newSensitivity: TiltSensitivity) {
        sensitivity = newSensitivity
        triggerAccumMs = 0L
        pendingDirection = TiltEvent.NONE
    }

    /** Call when entering Ready screen or starting fresh. */
    fun resetAll() {
        initialized = false
        filteredX = 0f
        filteredY = 0f
        filteredZ = 0f
        lastTimestampMs = 0L
        armState = TiltArmState.WAIT_NEUTRAL
        lastTiltDegrees = 0f
        neutralAccumMs = 0L
        triggerAccumMs = 0L
        pendingDirection = TiltEvent.NONE
        readyUprightAccumMs = 0L
    }

    /** Call when entering Ready screen to track a fresh 1-second upright hold. */
    fun resetReadyHold() {
        readyUprightAccumMs = 0L
    }

    /**
     * Call after each card feedback completes so the next card won't trigger
     * until the phone returns upright and rests there for 300ms.
     */
    fun resetForNextCard() {
        armState = TiltArmState.WAIT_NEUTRAL
        neutralAccumMs = 0L
        triggerAccumMs = 0L
        pendingDirection = TiltEvent.NONE
    }

    /** Lock detector immediately when a card is answered (e.g., via Tap button). */
    fun lock() {
        armState = TiltArmState.LOCKED
        neutralAccumMs = 0L
        triggerAccumMs = 0L
        pendingDirection = TiltEvent.NONE
    }

    /**
     * Feed a raw accelerometer sample `(x, y, z)` in m/s² with monotonic timestamp in ms.
     */
    fun processSample(x: Float, y: Float, z: Float, timestampMs: Long): TiltSampleOutput {
        val dtMs: Long
        if (!initialized) {
            filteredX = x
            filteredY = y
            filteredZ = z
            lastTimestampMs = timestampMs
            initialized = true
            dtMs = 0L
        } else {
            dtMs = (timestampMs - lastTimestampMs).coerceIn(0L, 120L)
            lastTimestampMs = timestampMs

            // Reject sudden jerks / bumps by attenuating the filter alpha when |a| != 1g
            val rawMag = sqrt(x * x + y * y + z * z)
            val gravityDeviation = abs(rawMag - GRAVITY_MPS2)
            val baseAlpha = if (dtMs > 0L) {
                dtMs / (filterTimeConstantMs + dtMs)
            } else {
                0f
            }
            val effectiveAlpha = if (gravityDeviation > JERK_THRESHOLD_MPS2) {
                baseAlpha * 0.15f
            } else {
                baseAlpha
            }

            filteredX += effectiveAlpha * (x - filteredX)
            filteredY += effectiveAlpha * (y - filteredY)
            filteredZ += effectiveAlpha * (z - filteredZ)
        }

        val mag = sqrt(filteredX * filteredX + filteredY * filteredY + filteredZ * filteredZ)
        val normalizedZ = if (mag > 0.5f) (filteredZ / mag).coerceIn(-1f, 1f) else 0f
        val tiltDeg = Math.toDegrees(asin(normalizedZ.toDouble())).toFloat()
        lastTiltDegrees = tiltDeg

        // Ready-screen continuous upright hold tracker (~1000ms)
        if (abs(tiltDeg) <= readyNeutralBandDeg && mag in 6.5f..13.5f) {
            readyUprightAccumMs = (readyUprightAccumMs + dtMs).coerceAtMost(readyUprightHoldMs)
        } else {
            readyUprightAccumMs = 0L
        }
        val uprightProgress = readyUprightAccumMs.toFloat() / readyUprightHoldMs.toFloat()
        val isUprightReady = readyUprightAccumMs >= readyUprightHoldMs

        var event = TiltEvent.NONE
        when (armState) {
            TiltArmState.LOCKED -> {
                // Ignore all tilts until resetForNextCard() is called.
            }

            TiltArmState.WAIT_NEUTRAL -> {
                if (abs(tiltDeg) <= sensitivity.neutralBandDeg) {
                    neutralAccumMs += dtMs
                    if (neutralAccumMs >= rearmNeutralHoldMs) {
                        armState = TiltArmState.ARMED
                        neutralAccumMs = 0L
                        triggerAccumMs = 0L
                        pendingDirection = TiltEvent.NONE
                    }
                } else {
                    neutralAccumMs = 0L
                }
            }

            TiltArmState.ARMED -> {
                val candidate = when {
                    tiltDeg <= -sensitivity.triggerAngleDeg -> TiltEvent.CORRECT
                    tiltDeg >= sensitivity.triggerAngleDeg -> TiltEvent.PASS
                    else -> TiltEvent.NONE
                }
                if (candidate == TiltEvent.NONE) {
                    pendingDirection = TiltEvent.NONE
                    triggerAccumMs = 0L
                } else if (candidate == pendingDirection) {
                    triggerAccumMs += dtMs
                    if (triggerAccumMs >= sensitivity.holdDurationMs) {
                        event = candidate
                        armState = TiltArmState.LOCKED
                        triggerAccumMs = 0L
                        pendingDirection = TiltEvent.NONE
                    }
                } else {
                    pendingDirection = candidate
                    triggerAccumMs = dtMs
                }
            }
        }

        return TiltSampleOutput(
            event = event,
            tiltDegrees = tiltDeg,
            armState = armState,
            uprightProgress = uprightProgress,
            isUprightReady = isUprightReady,
        )
    }

    companion object {
        const val GRAVITY_MPS2 = 9.80665f
        const val JERK_THRESHOLD_MPS2 = 5.5f
    }
}

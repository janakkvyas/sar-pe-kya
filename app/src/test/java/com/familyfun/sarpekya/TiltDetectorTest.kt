package com.familyfun.sarpekya

import com.familyfun.sarpekya.model.TiltSensitivity
import com.familyfun.sarpekya.sensor.TiltArmState
import com.familyfun.sarpekya.sensor.TiltDetector
import com.familyfun.sarpekya.sensor.TiltEvent
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import kotlin.math.cos
import kotlin.math.sin

class TiltDetectorTest {

    private val g = TiltDetector.GRAVITY_MPS2

    private fun accelForAngleDeg(angleDeg: Float, magnitude: Float = g): Triple<Float, Float, Float> {
        val rad = Math.toRadians(angleDeg.toDouble())
        val z = (magnitude * sin(rad)).toFloat()
        val y = (magnitude * cos(rad)).toFloat()
        return Triple(0f, y, z)
    }

    private fun feedAngle(
        detector: TiltDetector,
        angleDeg: Float,
        durationMs: Long,
        startMs: Long,
        stepMs: Long = 20L,
        magnitude: Float = g,
    ): List<TiltEvent> {
        val events = mutableListOf<TiltEvent>()
        val (x, y, z) = accelForAngleDeg(angleDeg, magnitude)
        var t = startMs
        while (t <= startMs + durationMs) {
            events.add(detector.processSample(x, y, z, t).event)
            t += stepMs
        }
        return events
    }

    @Test
    fun readyScreenRequiresOneSecondUprightHold() {
        val detector = TiltDetector(TiltSensitivity.MEDIUM)
        val (x, y, z) = accelForAngleDeg(0f)

        var ready = false
        for (i in 0..45) {
            val out = detector.processSample(x, y, z, i * 20L)
            if (out.isUprightReady) ready = true
        }
        // 900ms is not yet 1000ms
        assertFalse("Should not be ready at 900ms", ready)

        val finalOut = detector.processSample(x, y, z, 1040L)
        assertTrue("Should be ready after 1000ms upright", finalOut.isUprightReady)
        assertEquals(1f, finalOut.uprightProgress, 0.01f)
    }

    @Test
    fun smallLeansBelowThresholdAreIgnored() {
        val detector = TiltDetector(TiltSensitivity.MEDIUM)
        // Arm upright for 400ms
        feedAngle(detector, 0f, 400L, 0L)
        assertEquals(TiltArmState.ARMED, detector.armState)

        // Hold 40° lean toward floor for 1 full second — must NOT trigger Medium (55°)
        val events = feedAngle(detector, -40f, 1000L, 420L)
        assertTrue(events.all { it == TiltEvent.NONE })
    }

    @Test
    fun floorTiltTriggersCorrectOnlyAfterHoldDuration() {
        val detector = TiltDetector(TiltSensitivity.MEDIUM)
        feedAngle(detector, 0f, 400L, 0L)
        assertEquals(TiltArmState.ARMED, detector.armState)

        // Brief dip of 160ms should NOT trigger
        val brief = feedAngle(detector, -75f, 160L, 420L)
        assertTrue("Brief tilt must be ignored", brief.all { it == TiltEvent.NONE })

        // Return upright briefly, then hold solid floor tilt (-75°) long enough for low-pass + 250ms hold
        feedAngle(detector, 0f, 400L, 600L)
        val solid = feedAngle(detector, -75f, 900L, 1020L)
        assertEquals(1, solid.count { it == TiltEvent.CORRECT })
        assertEquals(TiltArmState.LOCKED, detector.armState)
    }

    @Test
    fun ceilingTiltTriggersPass() {
        val detector = TiltDetector(TiltSensitivity.MEDIUM)
        feedAngle(detector, 0f, 400L, 0L)
        val events = feedAngle(detector, 75f, 900L, 420L)
        assertEquals(1, events.count { it == TiltEvent.PASS })
        assertEquals(TiltArmState.LOCKED, detector.armState)
    }

    @Test
    fun singleNodNeverSkipsTwoCardsWithoutNeutralReturn() {
        val detector = TiltDetector(TiltSensitivity.MEDIUM)
        feedAngle(detector, 0f, 400L, 0L)
        val first = feedAngle(detector, -75f, 900L, 420L)
        assertEquals(1, first.count { it == TiltEvent.CORRECT })

        // Advance to next card while phone is STILL tilted down
        detector.resetForNextCard()
        assertEquals(TiltArmState.WAIT_NEUTRAL, detector.armState)
        val stillDown = feedAngle(detector, -75f, 1200L, 1340L)
        assertTrue("Must ignore tilt until returned upright", stillDown.all { it == TiltEvent.NONE })

        // Brief 150ms upright is NOT enough (needs 300ms)
        feedAngle(detector, 0f, 150L, 2560L)
        assertEquals(TiltArmState.WAIT_NEUTRAL, detector.armState)

        // Hold upright for 500ms so low-pass settles and 300ms neutral hold completes
        feedAngle(detector, 0f, 600L, 2730L)
        assertEquals(TiltArmState.ARMED, detector.armState)

        val second = feedAngle(detector, -75f, 900L, 3350L)
        assertEquals(1, second.count { it == TiltEvent.CORRECT })
    }

    @Test
    fun suddenJerkSpikeIsAttenuatedByLowPassFilter() {
        val detector = TiltDetector(TiltSensitivity.MEDIUM)
        feedAngle(detector, 0f, 400L, 0L)
        // High-G shake (2.5g) at steep angle for 220ms must NOT trigger
        val jerk = feedAngle(detector, -80f, 220L, 420L, magnitude = g * 2.5f)
        assertTrue("High-G jerk should be rejected", jerk.all { it == TiltEvent.NONE })
    }

    @Test
    fun sensitivityPresetsMatchDesignTargets() {
        assertEquals(65f, TiltSensitivity.BIG.triggerAngleDeg, 0.01f)
        assertEquals(300L, TiltSensitivity.BIG.holdDurationMs)
        assertEquals(55f, TiltSensitivity.MEDIUM.triggerAngleDeg, 0.01f)
        assertEquals(250L, TiltSensitivity.MEDIUM.holdDurationMs)
        assertEquals(45f, TiltSensitivity.SMALL.triggerAngleDeg, 0.01f)
        assertEquals(200L, TiltSensitivity.SMALL.holdDurationMs)
    }
}

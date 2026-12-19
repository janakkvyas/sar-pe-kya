package com.familyfun.sarpekya.audio

import android.content.Context
import android.os.Build
import android.os.VibrationEffect
import android.os.Vibrator
import android.os.VibratorManager

class HapticsManager(context: Context) {

    private var enabled = true

    private val vibrator: Vibrator? = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
        val manager = context.getSystemService(Context.VIBRATOR_MANAGER_SERVICE) as? VibratorManager
        manager?.defaultVibrator
    } else {
        @Suppress("DEPRECATION")
        context.getSystemService(Context.VIBRATOR_SERVICE) as? Vibrator
    }

    fun setEnabled(isEnabled: Boolean) {
        enabled = isEnabled
    }

    fun correct() = vibrate(longArrayOf(0, 60), intArrayOf(0, 210))

    fun pass() = vibrate(longArrayOf(0, 120), intArrayOf(0, 150))

    fun tick() = vibrate(longArrayOf(0, 30), intArrayOf(0, 120))

    fun roundEnd() = vibrate(longArrayOf(0, 110, 80, 180), intArrayOf(0, 200, 0, 240))

    private fun vibrate(timings: LongArray, amplitudes: IntArray) {
        if (!enabled) return
        val v = vibrator ?: return
        if (!v.hasVibrator()) return
        runCatching {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                v.vibrate(VibrationEffect.createWaveform(timings, amplitudes, -1))
            } else {
                @Suppress("DEPRECATION")
                v.vibrate(timings, -1)
            }
        }
    }
}

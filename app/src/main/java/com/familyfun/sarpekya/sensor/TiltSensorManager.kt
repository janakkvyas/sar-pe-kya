package com.familyfun.sarpekya.sensor

import android.content.Context
import android.hardware.Sensor
import android.hardware.SensorEvent
import android.hardware.SensorEventListener
import android.hardware.SensorManager
import android.os.SystemClock

class TiltSensorManager(
    context: Context,
    private val onSample: (x: Float, y: Float, z: Float, timestampMs: Long) -> Unit,
) : SensorEventListener {

    private val sensorManager = context.getSystemService(Context.SENSOR_SERVICE) as SensorManager
    private val accelerometer: Sensor? = sensorManager.getDefaultSensor(Sensor.TYPE_ACCELEROMETER)
    private var isRegistered = false

    val hasAccelerometer: Boolean
        get() = accelerometer != null

    fun start() {
        if (isRegistered || accelerometer == null) return
        isRegistered = sensorManager.registerListener(
            this,
            accelerometer,
            SensorManager.SENSOR_DELAY_GAME,
        )
    }

    fun stop() {
        if (!isRegistered) return
        sensorManager.unregisterListener(this)
        isRegistered = false
    }

    override fun onSensorChanged(event: SensorEvent?) {
        if (event == null || event.sensor.type != Sensor.TYPE_ACCELEROMETER) return
        val x = event.values[0]
        val y = event.values[1]
        val z = event.values[2]
        // Convert sensor timestamp (ns) or fall back to elapsedRealtime
        val tsMs = if (event.timestamp > 0L) {
            event.timestamp / 1_000_000L
        } else {
            SystemClock.elapsedRealtime()
        }
        onSample(x, y, z, tsMs)
    }

    override fun onAccuracyChanged(sensor: Sensor?, accuracy: Int) = Unit
}

package com.familyfun.sarpekya.audio

import android.content.Context
import android.media.AudioAttributes
import android.media.MediaPlayer
import android.media.SoundPool
import com.familyfun.sarpekya.R

enum class MusicTrack {
    NONE,
    MENU,
    PLAY,
}

enum class SfxType {
    CORRECT,
    PASS,
    COUNTDOWN,
    GO,
    LAST_FIVE,
    ROUND_END,
}

class SoundManager(private val context: Context) {

    private var musicEnabled = true
    private var sfxEnabled = true
    private var isAppInForeground = true
    private var currentTrack = MusicTrack.NONE
    private var desiredTrack = MusicTrack.MENU
    private var mediaPlayer: MediaPlayer? = null

    private val soundPool: SoundPool = SoundPool.Builder()
        .setMaxStreams(4)
        .setAudioAttributes(
            AudioAttributes.Builder()
                .setUsage(AudioAttributes.USAGE_GAME)
                .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION)
                .build()
        )
        .build()

    private val sfxMap: Map<SfxType, Int> = mapOf(
        SfxType.CORRECT to soundPool.load(context, R.raw.sfx_correct, 1),
        SfxType.PASS to soundPool.load(context, R.raw.sfx_pass, 1),
        SfxType.COUNTDOWN to soundPool.load(context, R.raw.sfx_countdown, 1),
        SfxType.GO to soundPool.load(context, R.raw.sfx_go, 1),
        SfxType.LAST_FIVE to soundPool.load(context, R.raw.sfx_last_five, 1),
        SfxType.ROUND_END to soundPool.load(context, R.raw.sfx_round_end, 1),
    )

    fun setPreferences(musicOn: Boolean, sfxOn: Boolean) {
        val musicChanged = musicEnabled != musicOn
        musicEnabled = musicOn
        sfxEnabled = sfxOn
        if (musicChanged) {
            if (!musicEnabled) {
                pauseMediaPlayer()
            } else if (isAppInForeground) {
                applyDesiredTrack()
            }
        }
    }

    fun setTrack(track: MusicTrack) {
        desiredTrack = track
        if (isAppInForeground && musicEnabled) {
            applyDesiredTrack()
        } else {
            pauseMediaPlayer()
        }
    }

    fun playSfx(type: SfxType) {
        if (!sfxEnabled || !isAppInForeground) return
        val id = sfxMap[type] ?: return
        soundPool.play(id, 0.9f, 0.9f, 1, 0, 1.0f)
    }

    fun onAppPause() {
        isAppInForeground = false
        pauseMediaPlayer()
    }

    fun onAppResume() {
        isAppInForeground = true
        if (musicEnabled) {
            applyDesiredTrack()
        }
    }

    private fun applyDesiredTrack() {
        if (desiredTrack == MusicTrack.NONE) {
            pauseMediaPlayer()
            return
        }
        if (currentTrack == desiredTrack && mediaPlayer != null) {
            if (mediaPlayer?.isPlaying == false) {
                runCatching { mediaPlayer?.start() }
            }
            return
        }
        releaseMediaPlayer()
        val rawRes = when (desiredTrack) {
            MusicTrack.MENU -> R.raw.bgm_menu
            MusicTrack.PLAY -> R.raw.bgm_play
            MusicTrack.NONE -> return
        }
        val volume = if (desiredTrack == MusicTrack.MENU) 0.34f else 0.28f
        mediaPlayer = MediaPlayer.create(context, rawRes)?.apply {
            isLooping = true
            setVolume(volume, volume)
            start()
        }
        currentTrack = desiredTrack
    }

    private fun pauseMediaPlayer() {
        runCatching {
            if (mediaPlayer?.isPlaying == true) {
                mediaPlayer?.pause()
            }
        }
    }

    private fun releaseMediaPlayer() {
        runCatching {
            mediaPlayer?.stop()
            mediaPlayer?.release()
        }
        mediaPlayer = null
        currentTrack = MusicTrack.NONE
    }

    fun release() {
        releaseMediaPlayer()
        soundPool.release()
    }
}

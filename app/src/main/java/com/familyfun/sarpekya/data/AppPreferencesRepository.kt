package com.familyfun.sarpekya.data

import android.content.Context
import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.booleanPreferencesKey
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import com.familyfun.sarpekya.model.AppSettings
import com.familyfun.sarpekya.model.ControlsMode
import com.familyfun.sarpekya.model.CustomFamilyCard
import com.familyfun.sarpekya.model.TiltSensitivity
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import kotlinx.serialization.encodeToString
import kotlinx.serialization.json.Json

private val Context.sarPeKyaDataStore: DataStore<Preferences> by preferencesDataStore(name = "sar_pe_kya_prefs")

class AppPreferencesRepository(private val context: Context) {

    private val json = Json {
        ignoreUnknownKeys = true
        encodeDefaults = true
    }

    private object Keys {
        val TILT_SENSITIVITY = stringPreferencesKey("tilt_sensitivity")
        val CONTROLS_MODE = stringPreferencesKey("controls_mode")
        val MUSIC_ENABLED = booleanPreferencesKey("music_enabled")
        val SFX_ENABLED = booleanPreferencesKey("sfx_enabled")
        val VIBRATION_ENABLED = booleanPreferencesKey("vibration_enabled")
        val CUSTOM_FAMILY_CARDS = stringPreferencesKey("custom_family_cards")
        fun bestScore(deckId: String) = intPreferencesKey("best_score_$deckId")
    }

    val settingsFlow: Flow<AppSettings> = context.sarPeKyaDataStore.data.map { prefs ->
        val sensitivity = prefs[Keys.TILT_SENSITIVITY]
            ?.let { runCatching { TiltSensitivity.valueOf(it) }.getOrNull() }
            ?: TiltSensitivity.MEDIUM
        val controls = prefs[Keys.CONTROLS_MODE]
            ?.let { runCatching { ControlsMode.valueOf(it) }.getOrNull() }
            ?: ControlsMode.BOTH
        AppSettings(
            tiltSensitivity = sensitivity,
            controlsMode = controls,
            musicEnabled = prefs[Keys.MUSIC_ENABLED] ?: true,
            sfxEnabled = prefs[Keys.SFX_ENABLED] ?: true,
            vibrationEnabled = prefs[Keys.VIBRATION_ENABLED] ?: true,
        )
    }

    val bestScoresFlow: Flow<Map<String, Int>> = context.sarPeKyaDataStore.data.map { prefs ->
        val map = mutableMapOf<String, Int>()
        for ((key, value) in prefs.asMap()) {
            val name = key.name
            if (name.startsWith("best_score_") && value is Int) {
                map[name.removePrefix("best_score_")] = value
            }
        }
        map
    }

    val customCardsFlow: Flow<List<CustomFamilyCard>> = context.sarPeKyaDataStore.data.map { prefs ->
        val raw = prefs[Keys.CUSTOM_FAMILY_CARDS] ?: return@map emptyList()
        runCatching { json.decodeFromString<List<CustomFamilyCard>>(raw) }
            .getOrDefault(emptyList())
    }

    suspend fun updateSettings(transform: (AppSettings) -> AppSettings) {
        context.sarPeKyaDataStore.edit { prefs ->
            val current = AppSettings(
                tiltSensitivity = prefs[Keys.TILT_SENSITIVITY]
                    ?.let { runCatching { TiltSensitivity.valueOf(it) }.getOrNull() }
                    ?: TiltSensitivity.MEDIUM,
                controlsMode = prefs[Keys.CONTROLS_MODE]
                    ?.let { runCatching { ControlsMode.valueOf(it) }.getOrNull() }
                    ?: ControlsMode.BOTH,
                musicEnabled = prefs[Keys.MUSIC_ENABLED] ?: true,
                sfxEnabled = prefs[Keys.SFX_ENABLED] ?: true,
                vibrationEnabled = prefs[Keys.VIBRATION_ENABLED] ?: true,
            )
            val next = transform(current)
            prefs[Keys.TILT_SENSITIVITY] = next.tiltSensitivity.name
            prefs[Keys.CONTROLS_MODE] = next.controlsMode.name
            prefs[Keys.MUSIC_ENABLED] = next.musicEnabled
            prefs[Keys.SFX_ENABLED] = next.sfxEnabled
            prefs[Keys.VIBRATION_ENABLED] = next.vibrationEnabled
        }
    }

    suspend fun saveBestScoreIfHigher(deckId: String, score: Int): Boolean {
        var isNewBest = false
        context.sarPeKyaDataStore.edit { prefs ->
            val key = Keys.bestScore(deckId)
            val existing = prefs[key] ?: 0
            if (score > existing) {
                prefs[key] = score
                isNewBest = true
            }
        }
        return isNewBest
    }

    suspend fun saveCustomCards(cards: List<CustomFamilyCard>) {
        context.sarPeKyaDataStore.edit { prefs ->
            prefs[Keys.CUSTOM_FAMILY_CARDS] = json.encodeToString(cards)
        }
    }
}

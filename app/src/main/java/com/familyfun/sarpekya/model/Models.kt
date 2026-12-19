package com.familyfun.sarpekya.model

import androidx.annotation.DrawableRes
import kotlinx.serialization.Serializable

enum class DeckCategory(val label: String) {
    LITTLE_ONES("Little ones"),
    KIDS("Kids"),
    FAMILY("Family"),
}

enum class DeckFilter(val label: String) {
    ALL("All"),
    LITTLE_ONES("Little ones"),
    KIDS("Kids"),
    FAMILY("Family"),
}

enum class RoundLength(
    val seconds: Int,
    val label: String,
    val shortLabel: String,
) {
    UNTIMED_10(0, "10 cards\nUntimed", "10 cards"),
    SEC_45(45, "45 sec", "45s"),
    SEC_60(60, "60 sec", "60s"),
    SEC_90(90, "90 sec", "90s");

    val isUntimed: Boolean get() = seconds == 0
}

/**
 * Calibrated accelerometer Z-axis tilt presets.
 * Screen to the floor => negative tiltDegrees => CORRECT.
 * Screen to the ceiling => positive tiltDegrees => PASS.
 */
enum class TiltSensitivity(
    val label: String,
    val description: String,
    val triggerAngleDeg: Float,
    val holdDurationMs: Long,
    val neutralBandDeg: Float,
) {
    BIG(
        label = "Big",
        description = "65° nod · extra steady",
        triggerAngleDeg = 65f,
        holdDurationMs = 300L,
        neutralBandDeg = 22f,
    ),
    MEDIUM(
        label = "Medium",
        description = "55° nod · recommended",
        triggerAngleDeg = 55f,
        holdDurationMs = 250L,
        neutralBandDeg = 22f,
    ),
    SMALL(
        label = "Small",
        description = "45° nod · gentle tilt",
        triggerAngleDeg = 45f,
        holdDurationMs = 200L,
        neutralBandDeg = 20f,
    ),
}

enum class ControlsMode(val label: String, val description: String) {
    TILT("Tilt", "Nod down or up on forehead"),
    TAP("Tap", "Bottom-corner buttons only"),
    BOTH("Both", "Tilt or tap bottom corners"),
}

data class CardItem(
    val word: String,
    val hint: String? = null,
    @DrawableRes val drawableRes: Int,
)

data class DeckInfo(
    val id: String,
    val name: String,
    val tip: String,
    val category: DeckCategory,
    val isToddler: Boolean,
    @DrawableRes val coverRes: Int,
    val accentHex: Long,
    val cards: List<CardItem>,
    val isMix: Boolean = false,
    val isCustom: Boolean = false,
)

@Serializable
data class CustomFamilyCard(
    val id: String,
    val word: String,
    val hint: String = "",
    val stickerKey: String = "star",
)

data class PlayedCardResult(
    val card: CardItem,
    val guessed: Boolean,
)

data class AppSettings(
    val tiltSensitivity: TiltSensitivity = TiltSensitivity.MEDIUM,
    val controlsMode: ControlsMode = ControlsMode.BOTH,
    val musicEnabled: Boolean = true,
    val sfxEnabled: Boolean = true,
    val vibrationEnabled: Boolean = true,
)

enum class FeedbackKind {
    NONE,
    CORRECT,
    PASS,
}

sealed class Screen {
    data object Splash : Screen()
    data object Home : Screen()
    data class DeckDetail(val deckId: String) : Screen()
    data class Ready(val deckId: String, val roundLength: RoundLength) : Screen()
    data object Play : Screen()
    data object Results : Screen()
    data object OurFamilyEditor : Screen()
    data object Settings : Screen()
}

data class ReadyState(
    val deck: DeckInfo? = null,
    val roundLength: RoundLength = RoundLength.SEC_60,
    val uprightProgress: Float = 0f,
    val isUprightHeld: Boolean = false,
    val countdownNumber: Int? = null,
    val tiltDegrees: Float = 0f,
    val hasAccelerometer: Boolean = true,
)

data class PlayState(
    val deck: DeckInfo? = null,
    val roundLength: RoundLength = RoundLength.SEC_60,
    val queue: List<CardItem> = emptyList(),
    val currentIndex: Int = 0,
    val secondsLeft: Int = 0,
    val score: Int = 0,
    val results: List<PlayedCardResult> = emptyList(),
    val feedback: FeedbackKind = FeedbackKind.NONE,
    val isPaused: Boolean = false,
    val cardVersion: Int = 0,
) {
    val currentCard: CardItem?
        get() = queue.getOrNull(currentIndex)
    val totalCards: Int
        get() = queue.size
}

data class ResultsState(
    val deck: DeckInfo? = null,
    val roundLength: RoundLength = RoundLength.SEC_60,
    val results: List<PlayedCardResult> = emptyList(),
    val score: Int = 0,
    val bestScore: Int = 0,
    val isNewBest: Boolean = false,
    val shouldCelebrate: Boolean = false,
)

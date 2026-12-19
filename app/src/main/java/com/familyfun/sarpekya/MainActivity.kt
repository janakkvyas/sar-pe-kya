package com.familyfun.sarpekya

import android.os.Bundle
import android.view.WindowManager
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.activity.viewModels
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.core.splashscreen.SplashScreen.Companion.installSplashScreen
import androidx.core.view.WindowCompat
import androidx.core.view.WindowInsetsCompat
import androidx.core.view.WindowInsetsControllerCompat
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.familyfun.sarpekya.model.Screen
import com.familyfun.sarpekya.ui.screens.DeckDetailScreen
import com.familyfun.sarpekya.ui.screens.HomeScreen
import com.familyfun.sarpekya.ui.screens.OurFamilyEditorScreen
import com.familyfun.sarpekya.ui.screens.PlayScreen
import com.familyfun.sarpekya.ui.screens.ReadyScreen
import com.familyfun.sarpekya.ui.screens.ResultsScreen
import com.familyfun.sarpekya.ui.screens.SettingsScreen
import com.familyfun.sarpekya.ui.screens.SplashScreen
import com.familyfun.sarpekya.ui.theme.SarPeKyaTheme
import com.familyfun.sarpekya.viewmodel.GameViewModel

class MainActivity : ComponentActivity() {

    private val viewModel: GameViewModel by viewModels()

    override fun onCreate(savedInstanceState: Bundle?) {
        installSplashScreen()
        super.onCreate(savedInstanceState)
        enableImmersiveFullscreen()

        setContent {
            SarPeKyaTheme {
                val screen by viewModel.screen.collectAsStateWithLifecycle()
                val settings by viewModel.settings.collectAsStateWithLifecycle()
                val bestScores by viewModel.bestScores.collectAsStateWithLifecycle()
                val customCards by viewModel.customCards.collectAsStateWithLifecycle()
                val allDecks by viewModel.allDecks.collectAsStateWithLifecycle()
                val selectedFilter by viewModel.selectedFilter.collectAsStateWithLifecycle()
                val selectedRoundLength by viewModel.selectedRoundLength.collectAsStateWithLifecycle()
                val readyState by viewModel.readyState.collectAsStateWithLifecycle()
                val playState by viewModel.playState.collectAsStateWithLifecycle()
                val resultsState by viewModel.resultsState.collectAsStateWithLifecycle()
                val liveTiltDegrees by viewModel.liveTiltDegrees.collectAsStateWithLifecycle()

                // Keep screen awake during Ready and Play screens
                val keepScreenOn = screen is Screen.Ready || screen is Screen.Play
                DisposableEffect(keepScreenOn) {
                    if (keepScreenOn) {
                        window.addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
                    } else {
                        window.clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
                    }
                    onDispose {
                        window.clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON)
                    }
                }

                BackHandler(enabled = screen !is Screen.Home && screen !is Screen.Splash) {
                    viewModel.navigateBack()
                }

                when (val current = screen) {
                    is Screen.Splash -> SplashScreen(
                        onFinished = { viewModel.finishSplash() },
                    )

                    is Screen.Home -> HomeScreen(
                        decks = viewModel.filteredDecks(selectedFilter, allDecks),
                        selectedFilter = selectedFilter,
                        bestScores = bestScores,
                        onSelectFilter = { viewModel.selectFilter(it) },
                        onSelectDeck = { viewModel.openDeck(it) },
                        onOpenSettings = { viewModel.openSettings() },
                        onOpenOurFamilyEditor = { viewModel.openOurFamilyEditor() },
                    )

                    is Screen.DeckDetail -> {
                        val deck = allDecks.firstOrNull { it.id == current.deckId }
                        if (deck != null) {
                            DeckDetailScreen(
                                deck = deck,
                                bestScore = bestScores[deck.id] ?: 0,
                                selectedRoundLength = selectedRoundLength,
                                controlsMode = settings.controlsMode,
                                onSelectRoundLength = { viewModel.selectRoundLength(it) },
                                onPlay = { viewModel.startReady(deck.id, selectedRoundLength) },
                                onEditCards = { viewModel.openOurFamilyEditor(returnToDeckId = deck.id) },
                                onBack = { viewModel.navigateBack() },
                            )
                        } else {
                            androidx.compose.runtime.LaunchedEffect(Unit) {
                                viewModel.goHome()
                            }
                        }
                    }

                    is Screen.Ready -> ReadyScreen(
                        state = readyState,
                        onStartNow = { viewModel.startCountdownNow() },
                        onBack = { viewModel.navigateBack() },
                    )

                    is Screen.Play -> PlayScreen(
                        state = playState,
                        controlsMode = settings.controlsMode,
                        onCorrect = { viewModel.answerCurrentCard(correct = true) },
                        onPass = { viewModel.answerCurrentCard(correct = false) },
                        onStop = { viewModel.stopRoundAndFinishOrHome() },
                        onResume = { viewModel.resumeFromPause() },
                    )

                    is Screen.Results -> ResultsScreen(
                        state = resultsState,
                        onPlayAgain = { viewModel.playAgain() },
                        onAllDecks = { viewModel.goHome() },
                    )

                    is Screen.OurFamilyEditor -> OurFamilyEditorScreen(
                        customCards = customCards,
                        onAddCard = { w, h, s -> viewModel.addCustomCard(w, h, s) },
                        onUpdateCard = { id, w, h, s -> viewModel.updateCustomCard(id, w, h, s) },
                        onDeleteCard = { id -> viewModel.deleteCustomCard(id) },
                        onPlay = {
                            if (customCards.isNotEmpty()) {
                                viewModel.startReady(com.familyfun.sarpekya.data.BuiltInDecks.OUR_FAMILY_DECK_ID, selectedRoundLength)
                            }
                        },
                        onBack = { viewModel.navigateBack() },
                    )

                    is Screen.Settings -> SettingsScreen(
                        settings = settings,
                        liveTiltDegrees = liveTiltDegrees,
                        onSelectTiltSensitivity = { viewModel.setTiltSensitivity(it) },
                        onSelectControlsMode = { viewModel.setControlsMode(it) },
                        onToggleMusic = { viewModel.setMusicEnabled(it) },
                        onToggleSfx = { viewModel.setSfxEnabled(it) },
                        onToggleVibration = { viewModel.setVibrationEnabled(it) },
                        onBack = { viewModel.navigateBack() },
                    )
                }
            }
        }
    }

    override fun onPause() {
        super.onPause()
        viewModel.onAppPause()
    }

    override fun onResume() {
        super.onResume()
        enableImmersiveFullscreen()
        viewModel.onAppResume()
    }

    private fun enableImmersiveFullscreen() {
        WindowCompat.setDecorFitsSystemWindows(window, false)
        val controller = WindowCompat.getInsetsController(window, window.decorView)
        controller.systemBarsBehavior = WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE
        controller.hide(WindowInsetsCompat.Type.systemBars())
    }
}

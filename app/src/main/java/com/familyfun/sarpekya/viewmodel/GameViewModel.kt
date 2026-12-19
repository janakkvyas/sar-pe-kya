package com.familyfun.sarpekya.viewmodel

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.familyfun.sarpekya.audio.HapticsManager
import com.familyfun.sarpekya.audio.MusicTrack
import com.familyfun.sarpekya.audio.SfxType
import com.familyfun.sarpekya.audio.SoundManager
import com.familyfun.sarpekya.data.AppPreferencesRepository
import com.familyfun.sarpekya.data.BuiltInDecks
import com.familyfun.sarpekya.model.AppSettings
import com.familyfun.sarpekya.model.ControlsMode
import com.familyfun.sarpekya.model.CustomFamilyCard
import com.familyfun.sarpekya.model.DeckCategory
import com.familyfun.sarpekya.model.DeckFilter
import com.familyfun.sarpekya.model.DeckInfo
import com.familyfun.sarpekya.model.FeedbackKind
import com.familyfun.sarpekya.model.PlayState
import com.familyfun.sarpekya.model.PlayedCardResult
import com.familyfun.sarpekya.model.ReadyState
import com.familyfun.sarpekya.model.ResultsState
import com.familyfun.sarpekya.model.RoundLength
import com.familyfun.sarpekya.model.Screen
import com.familyfun.sarpekya.model.TiltSensitivity
import com.familyfun.sarpekya.sensor.TiltDetector
import com.familyfun.sarpekya.sensor.TiltEvent
import com.familyfun.sarpekya.sensor.TiltSensorManager
import kotlinx.coroutines.Job
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import java.util.UUID

class GameViewModel(application: Application) : AndroidViewModel(application) {

    private val prefsRepo = AppPreferencesRepository(application)
    private val soundManager = SoundManager(application)
    private val hapticsManager = HapticsManager(application)
    private val tiltDetector = TiltDetector()
    private val sensorManager = TiltSensorManager(application) { x, y, z, ts ->
        handleSensorSample(x, y, z, ts)
    }

    private val _screen = MutableStateFlow<Screen>(Screen.Splash)
    val screen: StateFlow<Screen> = _screen.asStateFlow()

    private val _settings = MutableStateFlow(AppSettings())
    val settings: StateFlow<AppSettings> = _settings.asStateFlow()

    private val _bestScores = MutableStateFlow<Map<String, Int>>(emptyMap())
    val bestScores: StateFlow<Map<String, Int>> = _bestScores.asStateFlow()

    private val _customCards = MutableStateFlow<List<CustomFamilyCard>>(emptyList())
    val customCards: StateFlow<List<CustomFamilyCard>> = _customCards.asStateFlow()

    private val _allDecks = MutableStateFlow<List<DeckInfo>>(BuiltInDecks.buildAllDecks(emptyList()))
    val allDecks: StateFlow<List<DeckInfo>> = _allDecks.asStateFlow()

    private val _selectedFilter = MutableStateFlow(DeckFilter.ALL)
    val selectedFilter: StateFlow<DeckFilter> = _selectedFilter.asStateFlow()

    private val _selectedRoundLength = MutableStateFlow(RoundLength.SEC_60)
    val selectedRoundLength: StateFlow<RoundLength> = _selectedRoundLength.asStateFlow()

    private val _readyState = MutableStateFlow(ReadyState(hasAccelerometer = sensorManager.hasAccelerometer))
    val readyState: StateFlow<ReadyState> = _readyState.asStateFlow()

    private val _playState = MutableStateFlow(PlayState())
    val playState: StateFlow<PlayState> = _playState.asStateFlow()

    private val _resultsState = MutableStateFlow(ResultsState())
    val resultsState: StateFlow<ResultsState> = _resultsState.asStateFlow()

    private val _liveTiltDegrees = MutableStateFlow(0f)
    val liveTiltDegrees: StateFlow<Float> = _liveTiltDegrees.asStateFlow()

    private var countdownJob: Job? = null
    private var timerJob: Job? = null
    private var feedbackJob: Job? = null
    private var isProcessingAnswer = false
    private var lastCountdownStarted = false
    private var pendingReturnToDeckId: String? = null

    init {
        viewModelScope.launch {
            prefsRepo.settingsFlow.collect { s ->
                _settings.value = s
                tiltDetector.setSensitivity(s.tiltSensitivity)
                soundManager.setPreferences(s.musicEnabled, s.sfxEnabled)
                hapticsManager.setEnabled(s.vibrationEnabled)
            }
        }
        viewModelScope.launch {
            prefsRepo.bestScoresFlow.collect { map ->
                _bestScores.value = map
            }
        }
        viewModelScope.launch {
            prefsRepo.customCardsFlow.collect { list ->
                _customCards.value = list
                _allDecks.value = BuiltInDecks.buildAllDecks(list)
            }
        }
        soundManager.setTrack(MusicTrack.MENU)
    }

    fun filteredDecks(filter: DeckFilter, decks: List<DeckInfo>): List<DeckInfo> = when (filter) {
        DeckFilter.ALL -> decks
        DeckFilter.LITTLE_ONES -> decks.filter { it.category == DeckCategory.LITTLE_ONES }
        DeckFilter.KIDS -> decks.filter { it.category == DeckCategory.KIDS }
        DeckFilter.FAMILY -> decks.filter { it.category == DeckCategory.FAMILY }
    }

    fun deckById(deckId: String): DeckInfo? =
        _allDecks.value.firstOrNull { it.id == deckId }

    fun finishSplash() {
        if (_screen.value is Screen.Splash) {
            _screen.value = Screen.Home
            soundManager.setTrack(MusicTrack.MENU)
        }
    }

    fun selectFilter(filter: DeckFilter) {
        _selectedFilter.value = filter
    }

    fun openDeck(deckId: String) {
        val deck = deckById(deckId) ?: return
        _selectedRoundLength.value = if (deck.isToddler) RoundLength.UNTIMED_10 else RoundLength.SEC_60
        _screen.value = Screen.DeckDetail(deckId)
        updateSensorAndMusic()
    }

    fun selectRoundLength(roundLength: RoundLength) {
        _selectedRoundLength.value = roundLength
    }

    fun openSettings() {
        _screen.value = Screen.Settings
        updateSensorAndMusic()
    }

    fun openOurFamilyEditor(returnToDeckId: String? = null) {
        pendingReturnToDeckId = returnToDeckId
        _screen.value = Screen.OurFamilyEditor
        updateSensorAndMusic()
    }

    fun goHome() {
        cancelRoundJobs()
        isProcessingAnswer = false
        _screen.value = Screen.Home
        updateSensorAndMusic()
    }

    fun navigateBack(): Boolean {
        return when (val current = _screen.value) {
            is Screen.Splash -> false
            is Screen.Home -> false
            is Screen.DeckDetail -> {
                goHome()
                true
            }
            is Screen.Ready -> {
                cancelRoundJobs()
                _screen.value = Screen.DeckDetail(current.deckId)
                updateSensorAndMusic()
                true
            }
            is Screen.Play -> {
                stopRoundAndFinishOrHome()
                true
            }
            is Screen.Results -> {
                goHome()
                true
            }
            is Screen.OurFamilyEditor -> {
                val returnId = pendingReturnToDeckId
                pendingReturnToDeckId = null
                if (returnId != null) openDeck(returnId) else goHome()
                true
            }
            is Screen.Settings -> {
                goHome()
                true
            }
        }
    }

    fun startReady(deckId: String, roundLength: RoundLength = _selectedRoundLength.value) {
        val deck = deckById(deckId) ?: return
        if (deck.cards.isEmpty()) {
            if (deck.isCustom) openOurFamilyEditor(returnToDeckId = deckId)
            return
        }
        cancelRoundJobs()
        lastCountdownStarted = false
        tiltDetector.resetAll()
        _readyState.value = ReadyState(
            deck = deck,
            roundLength = roundLength,
            uprightProgress = 0f,
            isUprightHeld = false,
            countdownNumber = null,
            tiltDegrees = 0f,
            hasAccelerometer = sensorManager.hasAccelerometer,
        )
        _screen.value = Screen.Ready(deckId, roundLength)
        updateSensorAndMusic()
    }

    fun startCountdownNow() {
        if (_screen.value !is Screen.Ready || lastCountdownStarted) return
        lastCountdownStarted = true
        countdownJob?.cancel()
        countdownJob = viewModelScope.launch {
            for (num in listOf(3, 2, 1)) {
                _readyState.update { it.copy(countdownNumber = num, uprightProgress = 1f) }
                soundManager.playSfx(SfxType.COUNTDOWN)
                hapticsManager.tick()
                delay(900L)
            }
            launchPlayRound()
        }
    }

    private fun launchPlayRound() {
        val rs = _readyState.value
        val deck = rs.deck ?: return
        val shuffled = deck.cards.shuffled()
        val queue = if (rs.roundLength.isUntimed) {
            shuffled.take(10)
        } else {
            shuffled
        }
        isProcessingAnswer = false
        tiltDetector.resetForNextCard()
        _playState.value = PlayState(
            deck = deck,
            roundLength = rs.roundLength,
            queue = queue,
            currentIndex = 0,
            secondsLeft = rs.roundLength.seconds,
            score = 0,
            results = emptyList(),
            feedback = FeedbackKind.NONE,
            isPaused = false,
            cardVersion = 1,
        )
        _screen.value = Screen.Play
        soundManager.playSfx(SfxType.GO)
        hapticsManager.tick()
        updateSensorAndMusic()
        startTimerIfNeeded()
    }

    private fun startTimerIfNeeded() {
        timerJob?.cancel()
        val state = _playState.value
        if (state.roundLength.isUntimed || state.isPaused) return
        timerJob = viewModelScope.launch {
            while (_screen.value is Screen.Play && !_playState.value.isPaused) {
                delay(1000L)
                if (_screen.value !is Screen.Play || _playState.value.isPaused) break
                val next = (_playState.value.secondsLeft - 1).coerceAtLeast(0)
                _playState.update { it.copy(secondsLeft = next) }
                if (next in 1..5) {
                    soundManager.playSfx(SfxType.LAST_FIVE)
                    hapticsManager.tick()
                }
                if (next <= 0) {
                    finishRound()
                    break
                }
            }
        }
    }

    fun answerCurrentCard(correct: Boolean) {
        val current = _playState.value
        if (_screen.value !is Screen.Play || current.isPaused || isProcessingAnswer) return
        val card = current.currentCard ?: return

        isProcessingAnswer = true
        tiltDetector.lock()
        val updatedResults = current.results + PlayedCardResult(card = card, guessed = correct)
        val nextScore = if (correct) current.score + 1 else current.score

        _playState.update {
            it.copy(
                results = updatedResults,
                score = nextScore,
                feedback = if (correct) FeedbackKind.CORRECT else FeedbackKind.PASS,
            )
        }

        if (correct) {
            soundManager.playSfx(SfxType.CORRECT)
            hapticsManager.correct()
        } else {
            soundManager.playSfx(SfxType.PASS)
            hapticsManager.pass()
        }

        feedbackJob?.cancel()
        feedbackJob = viewModelScope.launch {
            delay(820L)
            if (_screen.value !is Screen.Play) return@launch
            if (_playState.value.isPaused) {
                _playState.update { it.copy(feedback = FeedbackKind.NONE) }
                isProcessingAnswer = false
                return@launch
            }
            val nextIdx = _playState.value.currentIndex + 1
            if (nextIdx >= _playState.value.queue.size) {
                finishRound()
            } else {
                _playState.update {
                    it.copy(
                        currentIndex = nextIdx,
                        feedback = FeedbackKind.NONE,
                        cardVersion = it.cardVersion + 1,
                    )
                }
                tiltDetector.resetForNextCard()
                isProcessingAnswer = false
            }
        }
    }

    fun resumeFromPause() {
        if (_screen.value !is Screen.Play || !_playState.value.isPaused) return
        _playState.update { it.copy(isPaused = false, feedback = FeedbackKind.NONE) }
        isProcessingAnswer = false
        tiltDetector.resetForNextCard()
        updateSensorAndMusic()
        startTimerIfNeeded()
    }

    fun stopRoundAndFinishOrHome() {
        val current = _playState.value
        if (current.results.isNotEmpty()) {
            finishRound()
        } else {
            cancelRoundJobs()
            goHome()
        }
    }

    private fun finishRound() {
        cancelRoundJobs()
        isProcessingAnswer = false
        val state = _playState.value
        val deck = state.deck ?: run {
            goHome()
            return
        }
        val score = state.score
        val currentBest = _bestScores.value[deck.id] ?: 0
        val optimisticBest = maxOf(currentBest, score)
        val isNewBest = score > currentBest && score > 0
        val total = maxOf(state.results.size, 1)
        val shouldCelebrate = isNewBest || score >= 4 || (score.toFloat() / total >= 0.6f && score >= 2)

        _resultsState.value = ResultsState(
            deck = deck,
            roundLength = state.roundLength,
            results = state.results,
            score = score,
            bestScore = optimisticBest,
            isNewBest = isNewBest,
            shouldCelebrate = shouldCelebrate,
        )
        _screen.value = Screen.Results
        soundManager.playSfx(SfxType.ROUND_END)
        hapticsManager.roundEnd()
        updateSensorAndMusic()

        if (score > 0) {
            viewModelScope.launch {
                val savedNew = prefsRepo.saveBestScoreIfHigher(deck.id, score)
                if (savedNew) {
                    _resultsState.update { it.copy(bestScore = score, isNewBest = true) }
                }
            }
        }
    }

    fun playAgain() {
        val rs = _resultsState.value
        val deck = rs.deck ?: run {
            goHome()
            return
        }
        startReady(deck.id, rs.roundLength)
    }

    // --- Settings ---
    fun setTiltSensitivity(value: TiltSensitivity) {
        viewModelScope.launch {
            prefsRepo.updateSettings { it.copy(tiltSensitivity = value) }
        }
    }

    fun setControlsMode(value: ControlsMode) {
        viewModelScope.launch {
            prefsRepo.updateSettings { it.copy(controlsMode = value) }
        }
    }

    fun setMusicEnabled(enabled: Boolean) {
        viewModelScope.launch {
            prefsRepo.updateSettings { it.copy(musicEnabled = enabled) }
        }
    }

    fun setSfxEnabled(enabled: Boolean) {
        viewModelScope.launch {
            prefsRepo.updateSettings { it.copy(sfxEnabled = enabled) }
        }
    }

    fun setVibrationEnabled(enabled: Boolean) {
        viewModelScope.launch {
            prefsRepo.updateSettings { it.copy(vibrationEnabled = enabled) }
        }
    }

    // --- Our Family custom card CRUD ---
    fun addCustomCard(word: String, hint: String, stickerKey: String) {
        val trimmed = word.trim()
        if (trimmed.isEmpty()) return
        val newCard = CustomFamilyCard(
            id = UUID.randomUUID().toString(),
            word = trimmed.take(40),
            hint = hint.trim().take(48),
            stickerKey = stickerKey,
        )
        val next = listOf(newCard) + _customCards.value
        viewModelScope.launch { prefsRepo.saveCustomCards(next) }
    }

    fun updateCustomCard(id: String, word: String, hint: String, stickerKey: String) {
        val trimmed = word.trim()
        if (trimmed.isEmpty()) return
        val next = _customCards.value.map {
            if (it.id == id) it.copy(word = trimmed.take(40), hint = hint.trim().take(48), stickerKey = stickerKey) else it
        }
        viewModelScope.launch { prefsRepo.saveCustomCards(next) }
    }

    fun deleteCustomCard(id: String) {
        val next = _customCards.value.filterNot { it.id == id }
        viewModelScope.launch { prefsRepo.saveCustomCards(next) }
    }

    // --- Lifecycle ---
    fun onAppPause() {
        soundManager.onAppPause()
        sensorManager.stop()
        if (_screen.value is Screen.Play && !_playState.value.isPaused) {
            timerJob?.cancel()
            feedbackJob?.cancel()
            isProcessingAnswer = false
            _playState.update { it.copy(isPaused = true, feedback = FeedbackKind.NONE) }
        } else if (_screen.value is Screen.Ready) {
            countdownJob?.cancel()
            lastCountdownStarted = false
            _readyState.update { it.copy(countdownNumber = null, uprightProgress = 0f, isUprightHeld = false) }
        }
    }

    fun onAppResume() {
        soundManager.onAppResume()
        updateSensorAndMusic()
    }

    private fun updateSensorAndMusic() {
        val s = _screen.value
        val needsSensor = s is Screen.Ready ||
            (s is Screen.Play && !_playState.value.isPaused && _settings.value.controlsMode != ControlsMode.TAP) ||
            s is Screen.Settings
        if (needsSensor) {
            sensorManager.start()
        } else {
            sensorManager.stop()
        }
        val track = when (s) {
            is Screen.Play -> MusicTrack.PLAY
            else -> MusicTrack.MENU
        }
        soundManager.setTrack(track)
    }

    private fun handleSensorSample(x: Float, y: Float, z: Float, timestampMs: Long) {
        val out = tiltDetector.processSample(x, y, z, timestampMs)
        _liveTiltDegrees.value = out.tiltDegrees

        when (_screen.value) {
            is Screen.Ready -> {
                if (!lastCountdownStarted) {
                    _readyState.update {
                        it.copy(
                            uprightProgress = out.uprightProgress,
                            isUprightHeld = out.uprightProgress > 0.05f,
                            tiltDegrees = out.tiltDegrees,
                        )
                    }
                    if (out.isUprightReady) {
                        startCountdownNow()
                    }
                }
            }

            is Screen.Play -> {
                if (_settings.value.controlsMode != ControlsMode.TAP && !_playState.value.isPaused) {
                    when (out.event) {
                        TiltEvent.CORRECT -> answerCurrentCard(correct = true)
                        TiltEvent.PASS -> answerCurrentCard(correct = false)
                        TiltEvent.NONE -> Unit
                    }
                }
            }

            else -> Unit
        }
    }

    private fun cancelRoundJobs() {
        countdownJob?.cancel()
        timerJob?.cancel()
        feedbackJob?.cancel()
    }

    override fun onCleared() {
        super.onCleared()
        cancelRoundJobs()
        sensorManager.stop()
        soundManager.release()
    }
}

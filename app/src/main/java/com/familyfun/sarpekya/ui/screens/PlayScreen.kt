package com.familyfun.sarpekya.ui.screens

import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.scaleIn
import androidx.compose.animation.slideInHorizontally
import androidx.compose.animation.slideOutHorizontally
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.CheckCircle
import androidx.compose.material.icons.rounded.Close
import androidx.compose.material.icons.rounded.PlayArrow
import androidx.compose.material.icons.rounded.SkipNext
import androidx.compose.material.icons.rounded.Star
import androidx.compose.material.icons.rounded.Stop
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.TextUnit
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.familyfun.sarpekya.model.ControlsMode
import com.familyfun.sarpekya.model.FeedbackKind
import com.familyfun.sarpekya.model.PlayState
import com.familyfun.sarpekya.ui.components.FestiveButton
import com.familyfun.sarpekya.ui.components.PillIconButton
import com.familyfun.sarpekya.ui.components.SparkleBackground
import com.familyfun.sarpekya.ui.theme.AlertRed
import com.familyfun.sarpekya.ui.theme.Baloo2FontFamily
import com.familyfun.sarpekya.ui.theme.CreamEdge
import com.familyfun.sarpekya.ui.theme.CreamIvory
import com.familyfun.sarpekya.ui.theme.DeepInk
import com.familyfun.sarpekya.ui.theme.IndigoBg
import com.familyfun.sarpekya.ui.theme.IndigoSurface
import com.familyfun.sarpekya.ui.theme.LeafGreen
import com.familyfun.sarpekya.ui.theme.LeafGreenShadow
import com.familyfun.sarpekya.ui.theme.Marigold
import com.familyfun.sarpekya.ui.theme.MarigoldShadow
import com.familyfun.sarpekya.ui.theme.NunitoFontFamily
import com.familyfun.sarpekya.ui.theme.PeacockBlue
import com.familyfun.sarpekya.ui.theme.SoftPeriwinkle
import com.familyfun.sarpekya.ui.theme.SunsetOrange
import com.familyfun.sarpekya.ui.theme.SunsetOrangeShadow
import com.familyfun.sarpekya.ui.theme.WarmWhite

@Composable
fun PlayScreen(
    state: PlayState,
    controlsMode: ControlsMode,
    onCorrect: () -> Unit,
    onPass: () -> Unit,
    onStop: () -> Unit,
    onResume: () -> Unit,
) {
    val showTapButtons = controlsMode == ControlsMode.TAP || controlsMode == ControlsMode.BOTH
    val isLowTime = !state.roundLength.isUntimed && state.secondsLeft in 1..5

    val inf = rememberInfiniteTransition(label = "timerPulse")
    val timerPulse by inf.animateFloat(
        initialValue = 1f,
        targetValue = 1.14f,
        animationSpec = infiniteRepeatable(tween(340, easing = FastOutSlowInEasing), RepeatMode.Reverse),
        label = "pulseScale",
    )

    SparkleBackground {
        Box(modifier = Modifier.fillMaxSize()) {
            Column(
                modifier = Modifier
                    .fillMaxSize()
                    .padding(horizontal = 22.dp, vertical = 12.dp),
                verticalArrangement = Arrangement.SpaceBetween,
            ) {
                // Top HUD: Stop | Timer / Card count | Score
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.SpaceBetween,
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    PillIconButton(onClick = onStop, containerColor = IndigoSurface.copy(alpha = 0.9f)) {
                        Icon(Icons.Rounded.Close, contentDescription = "Stop", tint = WarmWhite, modifier = Modifier.size(18.dp))
                        Text("Stop", fontFamily = Baloo2FontFamily, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = WarmWhite)
                    }

                    // Centered timer or untimed counter
                    Box(
                        modifier = Modifier
                            .graphicsLayer {
                                val s = if (isLowTime) timerPulse else 1f
                                scaleX = s
                                scaleY = s
                            }
                            .clip(RoundedCornerShape(99.dp))
                            .background(if (isLowTime) AlertRed else IndigoSurface)
                            .border(2.dp, if (isLowTime) WarmWhite else Marigold, RoundedCornerShape(99.dp))
                            .padding(horizontal = 28.dp, vertical = 5.dp),
                        contentAlignment = Alignment.Center,
                    ) {
                        Text(
                            text = if (state.roundLength.isUntimed) {
                                "${(state.currentIndex + 1).coerceAtMost(state.totalCards)} / ${state.totalCards}"
                            } else {
                                "${state.secondsLeft}s"
                            },
                            fontFamily = Baloo2FontFamily,
                            fontWeight = FontWeight.ExtraBold,
                            fontSize = 26.sp,
                            color = WarmWhite,
                        )
                    }

                    // Score pill
                    Row(
                        modifier = Modifier
                            .clip(RoundedCornerShape(99.dp))
                            .background(LeafGreen.copy(alpha = 0.25f))
                            .border(2.dp, LeafGreen, RoundedCornerShape(99.dp))
                            .padding(horizontal = 18.dp, vertical = 6.dp),
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(6.dp),
                    ) {
                        Icon(Icons.Rounded.Star, contentDescription = null, tint = Marigold, modifier = Modifier.size(22.dp))
                        Text(
                            text = "${state.score}",
                            fontFamily = Baloo2FontFamily,
                            fontWeight = FontWeight.ExtraBold,
                            fontSize = 24.sp,
                            color = WarmWhite,
                        )
                    }
                }

                // Center card stage readable from 3 metres away!
                Box(
                    modifier = Modifier
                        .weight(1f)
                        .fillMaxWidth()
                        .padding(
                            horizontal = 12.dp,
                            vertical = if (showTapButtons) 8.dp else 14.dp,
                        ),
                    contentAlignment = Alignment.Center,
                ) {
                    AnimatedContent(
                        targetState = state.cardVersion to state.currentCard,
                        transitionSpec = {
                            (slideInHorizontally(tween(240)) { it / 2 } + fadeIn(tween(180)) + scaleIn(tween(240), initialScale = 0.92f)) togetherWith
                                (slideOutHorizontally(tween(180)) { -it / 2 } + fadeOut(tween(150)))
                        },
                        label = "cardTransition",
                    ) { (_, card) ->
                        if (card != null) {
                            Row(
                                modifier = Modifier
                                    .fillMaxWidth(0.92f)
                                    .fillMaxHeight(if (showTapButtons) 0.96f else 0.94f)
                                    .shadow(14.dp, RoundedCornerShape(30.dp))
                                    .clip(RoundedCornerShape(30.dp))
                                    .background(CreamIvory)
                                    .border(4.dp, CreamEdge, RoundedCornerShape(30.dp))
                                    .padding(horizontal = 20.dp, vertical = 14.dp),
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.spacedBy(22.dp),
                            ) {
                                // Left: Big 1:1 bespoke storybook illustration
                                Box(
                                    modifier = Modifier
                                        .fillMaxHeight(0.96f)
                                        .aspectRatio(1f)
                                        .clip(RoundedCornerShape(22.dp))
                                        .background(CreamIvory),
                                    contentAlignment = Alignment.Center,
                                ) {
                                    Image(
                                        painter = painterResource(card.drawableRes),
                                        contentDescription = card.word,
                                        contentScale = ContentScale.Fit,
                                        modifier = Modifier.fillMaxSize(),
                                    )
                                }

                                // Right: Huge auto-fitted Baloo 2 word + optional hint
                                Column(
                                    modifier = Modifier
                                        .weight(1f)
                                        .fillMaxHeight(),
                                    verticalArrangement = Arrangement.Center,
                                    horizontalAlignment = Alignment.CenterHorizontally,
                                ) {
                                    val wordSize = fitWordFontSize(card.word)
                                    Text(
                                        text = card.word,
                                        fontFamily = Baloo2FontFamily,
                                        fontWeight = FontWeight.ExtraBold,
                                        fontSize = wordSize,
                                        lineHeight = wordSize * 1.02f,
                                        color = DeepInk,
                                        textAlign = TextAlign.Center,
                                        maxLines = 3,
                                    )
                                    if (!card.hint.isNullOrBlank()) {
                                        Spacer(Modifier.height(10.dp))
                                        Box(
                                            modifier = Modifier
                                                .clip(RoundedCornerShape(99.dp))
                                                .background(Marigold.copy(alpha = 0.22f))
                                                .border(1.5.dp, Marigold, RoundedCornerShape(99.dp))
                                                .padding(horizontal = 16.dp, vertical = 6.dp),
                                        ) {
                                            Text(
                                                text = card.hint,
                                                fontFamily = NunitoFontFamily,
                                                fontWeight = FontWeight.Bold,
                                                fontSize = 19.sp,
                                                color = Color(0xFF8A4B00),
                                                textAlign = TextAlign.Center,
                                            )
                                        }
                                    }
                                }
                            }
                        }
                    }
                }

                // Bottom row: ONLY bottom corners have Pass / Got it buttons in Tap or Both mode
                // (never along the left/right edges where hands grip the phone!)
                if (showTapButtons) {
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(horizontal = 4.dp),
                        horizontalArrangement = Arrangement.SpaceBetween,
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        FestiveButton(
                            onClick = onPass,
                            containerColor = SunsetOrange,
                            lipColor = SunsetOrangeShadow,
                            contentPadding = PaddingValues(horizontal = 24.dp, vertical = 10.dp),
                        ) {
                            Icon(Icons.Rounded.SkipNext, contentDescription = null, tint = WarmWhite, modifier = Modifier.size(22.dp))
                            Spacer(Modifier.width(6.dp))
                            Text("Pass", fontFamily = Baloo2FontFamily, fontWeight = FontWeight.ExtraBold, fontSize = 18.sp, color = WarmWhite)
                        }

                        if (controlsMode == ControlsMode.BOTH) {
                            Text(
                                text = "Tilt floor = Correct  ·  Tilt ceiling = Pass",
                                fontFamily = NunitoFontFamily,
                                fontWeight = FontWeight.Bold,
                                fontSize = 12.sp,
                                color = SoftPeriwinkle.copy(alpha = 0.78f),
                            )
                        }

                        FestiveButton(
                            onClick = onCorrect,
                            containerColor = LeafGreen,
                            lipColor = LeafGreenShadow,
                            contentPadding = PaddingValues(horizontal = 24.dp, vertical = 10.dp),
                        ) {
                            Icon(Icons.Rounded.CheckCircle, contentDescription = null, tint = WarmWhite, modifier = Modifier.size(22.dp))
                            Spacer(Modifier.width(6.dp))
                            Text("Got it", fontFamily = Baloo2FontFamily, fontWeight = FontWeight.ExtraBold, fontSize = 18.sp, color = WarmWhite)
                        }
                    }
                } else {
                    Text(
                        text = "Tilt toward floor = Correct  ·  Tilt toward ceiling = Pass",
                        fontFamily = NunitoFontFamily,
                        fontWeight = FontWeight.Bold,
                        fontSize = 13.sp,
                        color = PeacockBlue.copy(alpha = 0.8f),
                        textAlign = TextAlign.Center,
                        modifier = Modifier.fillMaxWidth(),
                    )
                }
            }

            // Full-screen Correct / Pass feedback burst
            AnimatedVisibility(
                visible = state.feedback != FeedbackKind.NONE,
                enter = fadeIn(tween(110)) + scaleIn(spring(dampingRatio = 0.65f, stiffness = 480f), initialScale = 0.86f),
                exit = fadeOut(tween(140)),
                modifier = Modifier.fillMaxSize(),
            ) {
                val isOk = state.feedback == FeedbackKind.CORRECT
                FeedbackBurst(isCorrect = isOk)
            }

            // Background pause overlay
            AnimatedVisibility(
                visible = state.isPaused,
                enter = fadeIn(tween(160)),
                exit = fadeOut(tween(140)),
                modifier = Modifier.fillMaxSize(),
            ) {
                Box(
                    modifier = Modifier
                        .fillMaxSize()
                        .background(IndigoBg.copy(alpha = 0.92f)),
                    contentAlignment = Alignment.Center,
                ) {
                    Column(
                        horizontalAlignment = Alignment.CenterHorizontally,
                        verticalArrangement = Arrangement.spacedBy(16.dp),
                    ) {
                        Text(
                            text = "Round Paused",
                            fontFamily = Baloo2FontFamily,
                            fontWeight = FontWeight.ExtraBold,
                            fontSize = 40.sp,
                            color = Marigold,
                        )
                        Text(
                            text = "Music and timer stopped while away.",
                            fontFamily = NunitoFontFamily,
                            fontWeight = FontWeight.SemiBold,
                            fontSize = 16.sp,
                            color = SoftPeriwinkle,
                        )
                        Row(horizontalArrangement = Arrangement.spacedBy(16.dp)) {
                            FestiveButton(
                                onClick = onStop,
                                containerColor = IndigoSurface,
                                lipColor = IndigoBg,
                                contentPadding = PaddingValues(horizontal = 24.dp, vertical = 12.dp),
                            ) {
                                Icon(Icons.Rounded.Stop, contentDescription = null, tint = SunsetOrange, modifier = Modifier.size(22.dp))
                                Spacer(Modifier.width(6.dp))
                                Text("End round", fontFamily = Baloo2FontFamily, fontWeight = FontWeight.Bold, fontSize = 18.sp, color = WarmWhite)
                            }
                            FestiveButton(
                                onClick = onResume,
                                containerColor = Marigold,
                                lipColor = MarigoldShadow,
                                contentPadding = PaddingValues(horizontal = 28.dp, vertical = 12.dp),
                            ) {
                                Icon(Icons.Rounded.PlayArrow, contentDescription = null, tint = DeepInk, modifier = Modifier.size(26.dp))
                                Spacer(Modifier.width(6.dp))
                                Text("Resume", fontFamily = Baloo2FontFamily, fontWeight = FontWeight.ExtraBold, fontSize = 20.sp, color = DeepInk)
                            }
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun FeedbackBurst(isCorrect: Boolean) {
    val pop = remember(isCorrect) { Animatable(0.6f) }
    LaunchedEffect(isCorrect) {
        pop.animateTo(1f, spring(dampingRatio = 0.48f, stiffness = 460f))
    }
    Box(
        modifier = Modifier
            .fillMaxSize()
            .background(if (isCorrect) LeafGreen else SunsetOrange),
        contentAlignment = Alignment.Center,
    ) {
        Column(
            horizontalAlignment = Alignment.CenterHorizontally,
            modifier = Modifier.graphicsLayer {
                scaleX = pop.value
                scaleY = pop.value
            },
        ) {
            Icon(
                imageVector = if (isCorrect) Icons.Rounded.CheckCircle else Icons.Rounded.SkipNext,
                contentDescription = null,
                tint = WarmWhite,
                modifier = Modifier.size(92.dp),
            )
            Text(
                text = if (isCorrect) "Correct!" else "Pass",
                fontFamily = Baloo2FontFamily,
                fontWeight = FontWeight.ExtraBold,
                fontSize = 72.sp,
                color = WarmWhite,
            )
        }
    }
}

private fun fitWordFontSize(word: String): TextUnit {
    val len = word.length
    return when {
        len <= 6 -> 68.sp
        len <= 11 -> 56.sp
        len <= 18 -> 44.sp
        len <= 28 -> 35.sp
        else -> 28.sp
    }
}

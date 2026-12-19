package com.familyfun.sarpekya.ui.screens

import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.scaleIn
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.rounded.ArrowBack
import androidx.compose.material.icons.rounded.PlayArrow
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.familyfun.sarpekya.R
import com.familyfun.sarpekya.model.ReadyState
import com.familyfun.sarpekya.ui.components.AnimatedMascot
import com.familyfun.sarpekya.ui.components.FestiveButton
import com.familyfun.sarpekya.ui.components.PillIconButton
import com.familyfun.sarpekya.ui.components.SparkleBackground
import com.familyfun.sarpekya.ui.theme.Baloo2FontFamily
import com.familyfun.sarpekya.ui.theme.DeepInk
import com.familyfun.sarpekya.ui.theme.IndigoSoft
import com.familyfun.sarpekya.ui.theme.LeafGreen
import com.familyfun.sarpekya.ui.theme.Marigold
import com.familyfun.sarpekya.ui.theme.MarigoldShadow
import com.familyfun.sarpekya.ui.theme.NunitoFontFamily
import com.familyfun.sarpekya.ui.theme.PeacockBlue
import com.familyfun.sarpekya.ui.theme.SoftPeriwinkle
import com.familyfun.sarpekya.ui.theme.WarmWhite

@Composable
fun ReadyScreen(
    state: ReadyState,
    onStartNow: () -> Unit,
    onBack: () -> Unit,
) {
    val progress by animateFloatAsState(
        targetValue = state.uprightProgress.coerceIn(0f, 1f),
        animationSpec = tween(durationMillis = 120),
        label = "uprightRing",
    )

    SparkleBackground {
        Box(
            modifier = Modifier
                .fillMaxSize()
                .padding(horizontal = 24.dp, vertical = 16.dp),
        ) {
            PillIconButton(
                onClick = onBack,
                modifier = Modifier.align(Alignment.TopStart),
            ) {
                Icon(Icons.Rounded.ArrowBack, contentDescription = "Back", tint = WarmWhite, modifier = Modifier.size(18.dp))
                Text("Back", fontFamily = Baloo2FontFamily, fontWeight = FontWeight.Bold, fontSize = 14.sp, color = WarmWhite)
            }

            if (state.deck != null) {
                Text(
                    text = state.deck.name,
                    fontFamily = Baloo2FontFamily,
                    fontWeight = FontWeight.Bold,
                    fontSize = 18.sp,
                    color = SoftPeriwinkle,
                    modifier = Modifier.align(Alignment.TopEnd).padding(top = 6.dp),
                )
            }

            AnimatedContent(
                targetState = state.countdownNumber,
                transitionSpec = {
                    (fadeIn(tween(150)) + scaleIn(spring(dampingRatio = 0.5f, stiffness = 420f), initialScale = 0.4f)) togetherWith
                        fadeOut(tween(140))
                },
                modifier = Modifier.align(Alignment.Center),
                label = "countdownStage",
            ) { number ->
                if (number != null) {
                    BouncingCountdownNumber(number = number)
                } else {
                    Row(
                        verticalAlignment = Alignment.CenterVertically,
                        horizontalArrangement = Arrangement.spacedBy(36.dp),
                    ) {
                        // Golu inside animated upright-hold ring
                        Box(
                            modifier = Modifier.size(218.dp),
                            contentAlignment = Alignment.Center,
                        ) {
                            Canvas(modifier = Modifier.fillMaxSize()) {
                                val stroke = 10.dp.toPx()
                                drawArc(
                                    color = IndigoSoft,
                                    startAngle = -90f,
                                    sweepAngle = 360f,
                                    useCenter = false,
                                    style = Stroke(width = stroke, cap = StrokeCap.Round),
                                )
                                drawArc(
                                    color = if (progress > 0.75f) LeafGreen else Marigold,
                                    startAngle = -90f,
                                    sweepAngle = progress * 360f,
                                    useCenter = false,
                                    style = Stroke(width = stroke, cap = StrokeCap.Round),
                                )
                            }
                            AnimatedMascot(
                                drawableRes = R.drawable.mascot_ready,
                                contentDescription = "Golu holding a card on forehead",
                                modifier = Modifier.size(176.dp),
                                bobAmplitudeDp = 4f,
                            )
                        }

                        Column(
                            horizontalAlignment = Alignment.Start,
                            verticalArrangement = Arrangement.spacedBy(10.dp),
                        ) {
                            Text(
                                text = "Place the phone\non your forehead",
                                fontFamily = Baloo2FontFamily,
                                fontWeight = FontWeight.ExtraBold,
                                fontSize = 38.sp,
                                lineHeight = 40.sp,
                                color = WarmWhite,
                            )
                            Text(
                                text = when {
                                    !state.hasAccelerometer -> "Tap Start now to begin playing."
                                    state.isUprightHeld -> "Hold steady… starting in a moment!"
                                    else -> "Hold upright facing everyone for 1 second\nto auto-start the countdown."
                                },
                                fontFamily = NunitoFontFamily,
                                fontWeight = FontWeight.SemiBold,
                                fontSize = 15.sp,
                                color = if (state.isUprightHeld) LeafGreen else PeacockBlue,
                                textAlign = TextAlign.Start,
                            )
                            Spacer(Modifier.height(4.dp))
                            FestiveButton(
                                onClick = onStartNow,
                                containerColor = Marigold,
                                lipColor = MarigoldShadow,
                                contentPadding = PaddingValues(horizontal = 26.dp, vertical = 12.dp),
                            ) {
                                Icon(Icons.Rounded.PlayArrow, contentDescription = null, tint = DeepInk, modifier = Modifier.size(24.dp))
                                Text(
                                    text = "Start now",
                                    fontFamily = Baloo2FontFamily,
                                    fontWeight = FontWeight.ExtraBold,
                                    fontSize = 20.sp,
                                    color = DeepInk,
                                )
                            }
                        }
                    }
                }
            }

            // Subtle bottom status when upright angle is being adjusted
            if (state.countdownNumber == null && state.hasAccelerometer) {
                Text(
                    text = "Screen faces your family  ·  Current tilt: ${state.tiltDegrees.toInt()}°",
                    fontFamily = NunitoFontFamily,
                    fontWeight = FontWeight.Bold,
                    fontSize = 12.sp,
                    color = SoftPeriwinkle,
                    modifier = Modifier
                        .align(Alignment.BottomCenter)
                        .fillMaxWidth(),
                    textAlign = TextAlign.Center,
                )
            }
        }
    }
}

@Composable
private fun BouncingCountdownNumber(number: Int) {
    val pop = remember(number) { Animatable(0.45f) }
    LaunchedEffect(number) {
        pop.animateTo(1f, spring(dampingRatio = 0.42f, stiffness = 400f))
    }
    Column(
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center,
        modifier = Modifier.graphicsLayer {
            scaleX = pop.value
            scaleY = pop.value
        },
    ) {
        Text(
            text = number.toString(),
            fontFamily = Baloo2FontFamily,
            fontWeight = FontWeight.ExtraBold,
            fontSize = 180.sp,
            lineHeight = 160.sp,
            color = when (number) {
                3 -> Marigold
                2 -> PeacockBlue
                else -> LeafGreen
            },
        )
        Text(
            text = "Get ready!",
            fontFamily = Baloo2FontFamily,
            fontWeight = FontWeight.Bold,
            fontSize = 28.sp,
            color = WarmWhite,
        )
    }
}

package com.familyfun.sarpekya.ui.components

import androidx.annotation.DrawableRes
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateDpAsState
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.RowScope
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.runtime.withFrameNanos
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.drawscope.rotate
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.familyfun.sarpekya.ui.theme.Baloo2FontFamily
import com.familyfun.sarpekya.ui.theme.IndigoBg
import com.familyfun.sarpekya.ui.theme.IndigoSoft
import com.familyfun.sarpekya.ui.theme.IndigoSurface
import com.familyfun.sarpekya.ui.theme.LeafGreen
import com.familyfun.sarpekya.ui.theme.Marigold
import com.familyfun.sarpekya.ui.theme.PeacockBlue
import com.familyfun.sarpekya.ui.theme.RaniMagenta
import com.familyfun.sarpekya.ui.theme.SoftPeriwinkle
import com.familyfun.sarpekya.ui.theme.SunsetOrange
import com.familyfun.sarpekya.ui.theme.WarmWhite
import kotlin.math.PI
import kotlin.math.cos
import kotlin.math.sin
import kotlin.random.Random

/**
 * Tactile 3D-lip festive button with spring press depth for 60 fps responsiveness.
 */
@Composable
fun FestiveButton(
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    containerColor: Color = Marigold,
    lipColor: Color = Color(0xFFD48200),
    contentPadding: PaddingValues = PaddingValues(horizontal = 24.dp, vertical = 12.dp),
    cornerRadius: Dp = 99.dp,
    lipHeight: Dp = 5.dp,
    enabled: Boolean = true,
    content: @Composable RowScope.() -> Unit,
) {
    val interactionSource = remember { MutableInteractionSource() }
    val pressed by interactionSource.collectIsPressedAsState()
    val offsetY by animateDpAsState(
        targetValue = if (pressed && enabled) lipHeight - 1.dp else 0.dp,
        animationSpec = spring(dampingRatio = 0.7f, stiffness = 900f),
        label = "btnPress",
    )
    val shape = RoundedCornerShape(cornerRadius)
    val actualContainer = if (enabled) containerColor else IndigoSoft
    val actualLip = if (enabled) lipColor else IndigoSurface

    Box(
        modifier = modifier
            .padding(bottom = lipHeight)
            .clickable(
                interactionSource = interactionSource,
                indication = null,
                enabled = enabled,
                onClick = onClick,
            ),
    ) {
        // 3D bottom lip
        Box(
            modifier = Modifier
                .matchParentSize()
                .offset(y = lipHeight)
                .clip(shape)
                .background(actualLip),
        )
        // Top clickable face
        Row(
            modifier = Modifier
                .offset(y = offsetY)
                .clip(shape)
                .background(actualContainer)
                .padding(contentPadding),
            horizontalArrangement = Arrangement.Center,
            verticalAlignment = Alignment.CenterVertically,
            content = content,
        )
    }
}

@Composable
fun PillIconButton(
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    containerColor: Color = IndigoSurface,
    content: @Composable RowScope.() -> Unit,
) {
    Row(
        modifier = modifier
            .clip(RoundedCornerShape(99.dp))
            .background(containerColor)
            .border(1.5.dp, IndigoSoft, RoundedCornerShape(99.dp))
            .clickable(onClick = onClick)
            .padding(horizontal = 16.dp, vertical = 9.dp),
        horizontalArrangement = Arrangement.spacedBy(8.dp),
        verticalAlignment = Alignment.CenterVertically,
        content = content,
    )
}

/**
 * Twinkling deep-indigo festive backdrop rendered efficiently on a single Canvas.
 */
@Composable
fun SparkleBackground(
    modifier: Modifier = Modifier,
    content: @Composable () -> Unit,
) {
    val stars = remember {
        val rng = Random(77)
        List(26) {
            Triple(
                Offset(rng.nextFloat(), rng.nextFloat()),
                rng.nextFloat() * 4f + 2.5f,
                rng.nextFloat() * 6.28f,
            )
        }
    }
    val inf = rememberInfiniteTransition(label = "stars")
    val phase by inf.animateFloat(
        initialValue = 0f,
        targetValue = (2f * PI).toFloat(),
        animationSpec = infiniteRepeatable(tween(4200, easing = LinearEasing), RepeatMode.Restart),
        label = "starPhase",
    )

    Box(
        modifier = modifier
            .fillMaxSize()
            .background(
                Brush.radialGradient(
                    colors = listOf(Color(0xFF2B1F6B), IndigoBg, Color(0xFF140E36)),
                    radius = 1200f,
                ),
            ),
    ) {
        Canvas(modifier = Modifier.fillMaxSize()) {
            stars.forEachIndexed { idx, (normPos, radiusDp, offsetPhase) ->
                val twinkle = 0.28f + 0.72f * ((sin(phase + offsetPhase) + 1f) * 0.5f)
                val cx = normPos.x * size.width
                val cy = normPos.y * size.height
                val r = radiusDp.dp.toPx() * (0.75f + 0.25f * twinkle)
                val color = when (idx % 4) {
                    0 -> Marigold.copy(alpha = 0.55f * twinkle)
                    1 -> WarmWhite.copy(alpha = 0.35f * twinkle)
                    2 -> PeacockBlue.copy(alpha = 0.35f * twinkle)
                    else -> RaniMagenta.copy(alpha = 0.28f * twinkle)
                }
                if (idx % 3 == 0) {
                    val p = Path().apply {
                        moveTo(cx, cy - r * 1.4f)
                        quadraticTo(cx, cy, cx + r * 1.4f, cy)
                        quadraticTo(cx, cy, cx, cy + r * 1.4f)
                        quadraticTo(cx, cy, cx - r * 1.4f, cy)
                        quadraticTo(cx, cy, cx, cy - r * 1.4f)
                        close()
                    }
                    drawPath(p, color)
                } else {
                    drawCircle(color, radius = r * 0.65f, center = Offset(cx, cy))
                }
            }
        }
        content()
    }
}

@Composable
fun AnimatedMascot(
    @DrawableRes drawableRes: Int,
    contentDescription: String,
    modifier: Modifier = Modifier,
    bobAmplitudeDp: Float = 6f,
    bobDurationMs: Int = 2200,
) {
    val inf = rememberInfiniteTransition(label = "mascot")
    val bob by inf.animateFloat(
        initialValue = -bobAmplitudeDp,
        targetValue = bobAmplitudeDp,
        animationSpec = infiniteRepeatable(
            animation = tween(bobDurationMs, easing = FastOutSlowInEasing),
            repeatMode = RepeatMode.Reverse,
        ),
        label = "mascotBob",
    )
    Image(
        painter = painterResource(drawableRes),
        contentDescription = contentDescription,
        contentScale = ContentScale.Fit,
        modifier = modifier.graphicsLayer {
            translationY = bob * density
        },
    )
}

private data class ConfettiPiece(
    val xStart: Float,
    val vx: Float,
    val vy: Float,
    val sizeDp: Float,
    val rotSpeed: Float,
    val rotStart: Float,
    val color: Color,
    val isCircle: Boolean,
)

/**
 * 60 fps frame-driven confetti overlay for Results screen celebrations.
 */
@Composable
fun ConfettiOverlay(
    active: Boolean,
    modifier: Modifier = Modifier,
) {
    if (!active) return
    val pieces = remember {
        val rng = Random(2026)
        val palette = listOf(Marigold, RaniMagenta, PeacockBlue, LeafGreen, SunsetOrange, WarmWhite)
        List(72) {
            ConfettiPiece(
                xStart = rng.nextFloat(),
                vx = (rng.nextFloat() - 0.5f) * 0.16f,
                vy = 0.24f + rng.nextFloat() * 0.28f,
                sizeDp = 6f + rng.nextFloat() * 6f,
                rotSpeed = (rng.nextFloat() - 0.5f) * 320f,
                rotStart = rng.nextFloat() * 360f,
                color = palette[it % palette.size],
                isCircle = it % 4 == 0,
            )
        }
    }

    var startNanos by remember { mutableLongStateOf(0L) }
    var elapsedNanos by remember { mutableLongStateOf(0L) }

    LaunchedEffect(active) {
        startNanos = 0L
        while (true) {
            withFrameNanos { now ->
                if (startNanos == 0L) startNanos = now
                elapsedNanos = now - startNanos
            }
        }
    }

    Canvas(modifier = modifier.fillMaxSize()) {
        val t = (elapsedNanos / 1_000_000_000f).coerceAtLeast(0f)
        pieces.forEachIndexed { idx, p ->
            val cycle = (t * p.vy + (idx * 0.037f)) % 1.25f
            val y = (cycle - 0.12f) * size.height
            val x = ((p.xStart + sin(t * 2.2f + idx) * 0.035f + p.vx * cycle) * size.width)
            val s = p.sizeDp.dp.toPx()
            val rot = p.rotStart + t * p.rotSpeed
            if (y in -s..(size.height + s)) {
                rotate(degrees = rot, pivot = Offset(x, y)) {
                    if (p.isCircle) {
                        drawCircle(p.color, radius = s * 0.45f, center = Offset(x, y))
                    } else {
                        drawRect(
                            color = p.color,
                            topLeft = Offset(x - s * 0.6f, y - s * 0.28f),
                            size = Size(s * 1.2f, s * 0.56f),
                        )
                    }
                }
            }
        }
    }
}

/**
 * Interactive tilt angle meter for the Settings screen so families can see the
 * Big / Medium / Small trigger zones live before starting a round.
 */
@Composable
fun LiveTiltBar(
    tiltDegrees: Float,
    triggerAngleDeg: Float,
    modifier: Modifier = Modifier,
) {
    val clamped = tiltDegrees.coerceIn(-90f, 90f)
    val norm = (clamped + 90f) / 180f // 0 = -90 (Correct/floor), 0.5 = 0 (Upright), 1 = +90 (Pass/ceiling)
    val trigLeft = (90f - triggerAngleDeg) / 180f
    val trigRight = (90f + triggerAngleDeg) / 180f

    val dotColor = when {
        clamped <= -triggerAngleDeg -> LeafGreen
        clamped >= triggerAngleDeg -> SunsetOrange
        else -> Marigold
    }

    Box(modifier = modifier.fillMaxWidth()) {
        Canvas(
            modifier = Modifier
                .fillMaxWidth()
                .height(34.dp)
                .clip(RoundedCornerShape(99.dp))
                .background(IndigoBg)
                .border(1.5.dp, IndigoSoft, RoundedCornerShape(99.dp)),
        ) {
            val w = size.width
            val h = size.height
            // Correct (floor) zone on left
            drawRect(
                color = LeafGreen.copy(alpha = 0.30f),
                topLeft = Offset.Zero,
                size = Size(w * trigLeft, h),
            )
            // Pass (ceiling) zone on right
            drawRect(
                color = SunsetOrange.copy(alpha = 0.30f),
                topLeft = Offset(w * trigRight, 0f),
                size = Size(w * (1f - trigRight), h),
            )
            // Trigger marker lines
            drawLine(LeafGreen, Offset(w * trigLeft, 0f), Offset(w * trigLeft, h), strokeWidth = 4f)
            drawLine(SunsetOrange, Offset(w * trigRight, 0f), Offset(w * trigRight, h), strokeWidth = 4f)
            // Center upright guide
            drawLine(SoftPeriwinkle.copy(alpha = 0.5f), Offset(w * 0.5f, 4f), Offset(w * 0.5f, h - 4f), strokeWidth = 3f)
            // Live indicator dot
            val cx = (norm * w).coerceIn(14f, w - 14f)
            drawCircle(WarmWhite, radius = 12.dp.toPx(), center = Offset(cx, h / 2f))
            drawCircle(dotColor, radius = 8.5.dp.toPx(), center = Offset(cx, h / 2f))
        }
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(top = 38.dp, start = 4.dp, end = 4.dp),
            horizontalArrangement = Arrangement.SpaceBetween,
        ) {
            Text(
                text = "Floor · Correct (-${triggerAngleDeg.toInt()}°)",
                color = LeafGreen,
                fontFamily = Baloo2FontFamily,
                fontWeight = FontWeight.Bold,
                fontSize = 12.sp,
            )
            Text(
                text = "${clamped.toInt()}°",
                color = WarmWhite,
                fontFamily = Baloo2FontFamily,
                fontWeight = FontWeight.Bold,
                fontSize = 13.sp,
            )
            Text(
                text = "Ceiling · Pass (+${triggerAngleDeg.toInt()}°)",
                color = SunsetOrange,
                fontFamily = Baloo2FontFamily,
                fontWeight = FontWeight.Bold,
                fontSize = 12.sp,
            )
        }
    }
}

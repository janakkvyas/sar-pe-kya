package com.familyfun.sarpekya.ui.screens

import androidx.compose.animation.core.Animatable
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.size
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.familyfun.sarpekya.R
import com.familyfun.sarpekya.ui.components.SparkleBackground
import com.familyfun.sarpekya.ui.theme.Baloo2FontFamily
import com.familyfun.sarpekya.ui.theme.Marigold
import com.familyfun.sarpekya.ui.theme.NunitoFontFamily
import com.familyfun.sarpekya.ui.theme.SoftPeriwinkle
import kotlinx.coroutines.delay

@Composable
fun SplashScreen(onFinished: () -> Unit) {
    val scale = remember { Animatable(0.68f) }
    val alpha = remember { Animatable(0f) }

    LaunchedEffect(Unit) {
        alpha.animateTo(1f, animationSpec = tween(320))
        scale.animateTo(1f, animationSpec = spring(dampingRatio = 0.56f, stiffness = 280f))
        delay(820L)
        onFinished()
    }

    SparkleBackground {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .graphicsLayer {
                    this.alpha = alpha.value
                    scaleX = scale.value
                    scaleY = scale.value
                },
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.Center,
        ) {
            Image(
                painter = painterResource(R.drawable.splash_emblem),
                contentDescription = "Sar Pe Kya mascot Golu",
                contentScale = ContentScale.Fit,
                modifier = Modifier.size(196.dp),
            )
            Spacer(Modifier.height(6.dp))
            Text(
                text = "Sar Pe Kya?",
                fontFamily = Baloo2FontFamily,
                fontWeight = FontWeight.ExtraBold,
                fontSize = 46.sp,
                color = Marigold,
            )
            Text(
                text = "Family Forehead Guessing Game",
                fontFamily = NunitoFontFamily,
                fontWeight = FontWeight.Bold,
                fontSize = 15.sp,
                color = SoftPeriwinkle,
            )
        }
    }
}

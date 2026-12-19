package com.familyfun.sarpekya.ui.theme

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable

private val SarPeKyaColorScheme = darkColorScheme(
    primary = Marigold,
    onPrimary = DeepInk,
    secondary = PeacockBlue,
    onSecondary = WarmWhite,
    tertiary = RaniMagenta,
    onTertiary = WarmWhite,
    background = IndigoBg,
    onBackground = WarmWhite,
    surface = IndigoSurface,
    onSurface = WarmWhite,
    surfaceVariant = IndigoSoft,
    onSurfaceVariant = SoftPeriwinkle,
)

@Composable
fun SarPeKyaTheme(content: @Composable () -> Unit) {
    MaterialTheme(
        colorScheme = SarPeKyaColorScheme,
        typography = SarPeKyaTypography,
        content = content,
    )
}

# Keep kotlinx.serialization models and generated serializers
-keepattributes *Annotation*, InnerClasses
-dontnote kotlinx.serialization.AnnotationsKt
-keepclassmembers class kotlinx.serialization.json.** {
    *** Companion;
}
-keepclasseswithmembers class kotlinx.serialization.json.** {
    kotlinx.serialization.KSerializer serializer(...);
}
-keep,includedescriptorclasses class com.familyfun.sarpekya.model.**$$serializer { *; }
-keepclassmembers class com.familyfun.sarpekya.model.** {
    *** Companion;
}
-keepclasseswithmembers class com.familyfun.sarpekya.model.** {
    kotlinx.serialization.KSerializer serializer(...);
}
-keep class com.familyfun.sarpekya.model.CustomFamilyCard { *; }

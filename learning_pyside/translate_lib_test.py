from deep_translator import MyMemoryTranslator

# Note: MyMemory works best when you specify the source language instead of 'auto'
translated = MyMemoryTranslator(source='en-US', target='de-DE').translate("Hello, how are you?")
print(translated)  # Hallo, wie geht es dir?

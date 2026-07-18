from src.extractor import PDFExtractor
from src.detector import PIIDetector
from src.faker_utils import FakeGenerator
from src.replacer import TextReplacer
from src.writer import DocWriter
from collections import Counter


INPUT = "input/Red Herring Prospectus.pdf"
OUTPUT = "output/Redacted_Prospectus.docx"

print("Extracting PDF...")
extractor = PDFExtractor(INPUT)
text = extractor.extract()

print("Detecting PII...")
detector = PIIDetector()
detections = detector.detect(text)

counter = Counter()

for entity in detections:
    counter[entity.entity_type] += 1

print("\nDetected PII Summary")
print("-" * 30)

for entity_type, count in sorted(counter.items()):
    print(f"{entity_type:<20}: {count}")


print(f"Detected {len(detections)} PII entities.")

print("Generating fake replacements...")
faker = FakeGenerator()

print("Replacing PII...")
replacer = TextReplacer(text, detections, faker)
redacted = replacer.replace()

print("Writing DOCX...")
writer = DocWriter()
writer.save(redacted, OUTPUT)

print("Done!")
print(f"Saved to {OUTPUT}")
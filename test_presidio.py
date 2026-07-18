from presidio_analyzer import AnalyzerEngine

analyzer = AnalyzerEngine()

text = """
My name is Rashi Patil.

Email: rashi@gmail.com

Phone: +91 9876543210
"""

results = analyzer.analyze(
    text=text,
    language="en"
)

for r in results:
    print(r)
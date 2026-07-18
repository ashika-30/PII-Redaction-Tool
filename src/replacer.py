class TextReplacer:

    def __init__(self, text, detections, faker):

        self.text = text
        self.detections = detections
        self.faker = faker

    def replace(self):

        text = self.text

        detections = sorted(
            self.detections,
            key=lambda x: x.start,
            reverse=True
        )

        for item in detections:

            original = text[item.start:item.end]

            fake = self.faker.get_fake(
                item.entity_type,
                original
            )

            text = (
                text[:item.start]
                + fake
                + text[item.end:]
            )

        return text
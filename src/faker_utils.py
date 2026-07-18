from faker import Faker

fake = Faker("en_IN")


class FakeGenerator:

    def __init__(self):
        self.cache = {}

    def get_fake(self, entity_type, original):

        if original in self.cache:
            return self.cache[original]

        if entity_type == "PERSON":
            value = fake.name()

        elif entity_type == "EMAIL_ADDRESS":
            value = fake.email()

        elif entity_type == "PHONE_NUMBER":
            value = "+91 " + str(fake.random_int(6000000000, 9999999999))

        elif entity_type == "LOCATION":
            value = fake.address().replace("\n", ", ")

        elif entity_type == "ORGANIZATION":
            value = fake.company()

        elif entity_type == "CREDIT_CARD":
            value = fake.credit_card_number()

        elif entity_type == "DATE_TIME":
            value = str(fake.date())

        elif entity_type == "IP_ADDRESS":
            value = fake.ipv4()

        else:
            value = "[REDACTED]"

        self.cache[original] = value

        return value
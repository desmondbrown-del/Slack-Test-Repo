class PaymentProcessor:
    def __init__(self, gateway):
        self.gateway = gateway

    def process_credit_card(self, card_number, expiry, cvv, amount):
        # Validates card and processes payment
        if not self.validate_card(card_number, expiry):
            return "Invalid card details"
        result = self.gateway.charge(card_number, expiry, amount)
        return result

    def process_paypal(self, paypal_id, amount):
        # Process PayPal payment
        result = self.gateway.charge_paypal(paypal_id, amount)
        return result

    def validate_card(self, card_number, expiry):
        # Simple validation
        return len(card_number) in [15, 16]

# Missing: Error logging and retry mechanism
# Missing: Tokenization for stored cards

def validate_amount(amount):

    try:
        amount = float(amount)

        if amount > 0:
            return True

        return False

    except ValueError:
        return False


def validate_text(text):

    return text.strip() != ""
"""
Credit Card Brand Validation Module

This module provides functionality to validate credit card brands based on card number patterns.
Supported brands: MasterCard, Visa, American Express, Diners Club, Discover, EnRoute, JCB, Voyager, HiperCard, and Aura.
"""

import re
from enum import Enum
from typing import Optional, Tuple


class CardBrand(Enum):
    """Enumeration of supported credit card brands."""
    MASTERCARD = "MasterCard"
    VISA = "Visa"
    AMERICAN_EXPRESS = "American Express"
    DINERS_CLUB = "Diners Club"
    DISCOVER = "Discover"
    ENROUTE = "EnRoute"
    JCB = "JCB"
    VOYAGER = "Voyager"
    HIPERCARD = "HiperCard"
    AURA = "Aura"


class CreditCardValidator:
    """Validates credit card numbers and identifies their brands."""
    
    # Card brand patterns (IIN ranges and prefixes)
    CARD_PATTERNS = {
        CardBrand.VISA: {
            "pattern": r"^4[0-9]{12}(?:[0-9]{3})?$",
            "length": [13, 16]
        },
        CardBrand.MASTERCARD: {
            "pattern": r"^(?:5[0-9]{3}|222[1-9]|22[3-9][0-9]|2[3-6][0-9]{2}|27[01][0-9]|2720)[0-9]{12}$",
            "length": [16]
        },
        CardBrand.AMERICAN_EXPRESS: {
            "pattern": r"^3[47][0-9]{13}$",
            "length": [15]
        },
        CardBrand.DINERS_CLUB: {
            "pattern": r"^3(?:0[0-5]|[68][0-9])[0-9]{11}$",
            "length": [14]
        },
        CardBrand.DISCOVER: {
            "pattern": r"^6(?:011|5[0-9]{2})[0-9]{12}$",
            "length": [16]
        },
        CardBrand.JCB: {
            "pattern": r"^(?:2131|1800|35\d{3})\d{11}$",
            "length": [16]
        },
        CardBrand.ENROUTE: {
            "pattern": r"^(?:2014|2149)[0-9]{11,15}$",
            "length": [15, 16]
        },
        CardBrand.VOYAGER: {
            "pattern": r"^(?:1800|8699)[0-9]{11,15}$",
            "length": [15, 16]
        },
        CardBrand.HIPERCARD: {
            "pattern": r"^3841[0-9]{11,15}$",
            "length": [15, 16]
        },
        CardBrand.AURA: {
            "pattern": r"^(?:5078|6062)[0-9]{11,15}$",
            "length": [15, 16]
        }
    }
    
    @staticmethod
    def validate(card_number: str) -> Tuple[bool, Optional[CardBrand]]:
        """
        Validates a credit card number and identifies its brand.
        
        Args:
            card_number: The credit card number to validate (can include spaces or dashes)
            
        Returns:
            A tuple of (is_valid, card_brand) where:
            - is_valid: Boolean indicating if the card number is valid
            - card_brand: CardBrand enum if valid, None otherwise
        """
        # Remove spaces and dashes
        cleaned_number = card_number.replace(" ", "").replace("-", "")
        
        # Check if it contains only digits
        if not cleaned_number.isdigit():
            return False, None
        
        # Identify the brand
        brand = CreditCardValidator._identify_brand(cleaned_number)
        
        if brand is None:
            return False, None
        
        # Validate using Luhn algorithm
        is_valid = CreditCardValidator._luhn_check(cleaned_number)
        
        return is_valid, brand if is_valid else None
    
    @staticmethod
    def _identify_brand(card_number: str) -> Optional[CardBrand]:
        """
        Identifies the credit card brand based on IIN patterns.
        
        Args:
            card_number: The cleaned credit card number
            
        Returns:
            The identified CardBrand or None if no match
        """
        for brand, config in CreditCardValidator.CARD_PATTERNS.items():
            if re.match(config["pattern"], card_number):
                return brand
        return None
    
    @staticmethod
    def _luhn_check(card_number: str) -> bool:
        """
        Validates a card number using the Luhn algorithm.
        
        Args:
            card_number: The card number to validate
            
        Returns:
            True if valid, False otherwise
        """
        def digits_of(n):
            return [int(d) for d in str(n)]
        
        digits = digits_of(card_number)
        odd_digits = digits[-1::-2]
        even_digits = digits[-2::-2]
        checksum = sum(odd_digits)
        for d in even_digits:
            checksum += sum(digits_of(d * 2))
        return checksum % 10 == 0
    
    @staticmethod
    def get_all_brands() -> list:
        """
        Returns a list of all supported card brands.
        
        Returns:
            List of CardBrand enums
        """
        return list(CardBrand)


# Convenience function for simple validation
def validate_card_brand(card_number: str) -> Tuple[bool, Optional[str]]:
    """
    Simple function to validate a credit card number and get its brand.
    
    Args:
        card_number: The credit card number to validate
        
    Returns:
        A tuple of (is_valid, brand_name) where brand_name is a string or None
    """
    is_valid, brand = CreditCardValidator.validate(card_number)
    brand_name = brand.value if brand else None
    return is_valid, brand_name


if __name__ == "__main__":
    # Example usage
    test_cards = [
        "4916494896427952",  # Valid Visa
        "5254523266849556",  # Valid MasterCard
        "371686675254194",   # Valid American Express
        "30216686807500",    # Valid Diners Club
        "6011526712732153",  # Valid Discover
        "214916130662736",   # Valid EnRoute
        "3557500978627024",  # Valid JCB
        "869938178223948",   # Valid Voyager
        "6062821499384767",  # Valid HiperCard
        "5035835670241964",  # Valid Aura
        "1234567890123456",  # Invalid
    ]
    
    print("Credit Card Validation Examples:\n")
    for card in test_cards:
        is_valid, brand = validate_card_brand(card)
        status = "✓ Valid" if is_valid else "✗ Invalid"
        brand_text = f" ({brand})" if brand else ""
        print(f"{card}: {status}{brand_text}")

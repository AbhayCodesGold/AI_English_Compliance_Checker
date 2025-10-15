import re
import logging

logger: logging.Logger = logging.getLogger("app_logger")
def clean_text(text: str) -> str:
    """
    Final text cleanup utility.
    Performs normalization, punctuation fixes, spacing, and capitalization.
    This ensures consistent professional output for rewritten text.
    """
    if not text:
        logger.warning("No text provided for cleaning.")
        return ""
    try:
        #remove extra spaces,tabs and newlines
        text = re.sub(r"\s+", " ", text).strip()
        #fix spacing around punctuation
        text = re.sub(r"\s+([.,!?;:])", r"\1", text)
        #fix missing space after punctuation
        text = re.sub(r"([.,!?:;])(?=[A-Za-z])", r"\1 ", text)
        #capitalize first letter of sentences
        text = re.sub(r"(?<=[.!?]\s+)([a-z])",lambda m: m.group().upper(),text)
        #remove redundant periods
        text = re.sub(r"\.{2,}", ".", text)
        #normalise quotes
        ttext = text.replace("“", '"').replace("”", '"').replace("’", "'")
        #ensure single spaces between words
        text = re.sub(r"\s{2,}", " ", text)

        logger.debug("Text cleaned and normalised successfully.")
        return text
    
    except Exception as e:
        logger.error(f"Error during text cleaning: {e}")
        return text
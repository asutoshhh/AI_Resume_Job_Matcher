import re 
def clean_text(text):
    # convert text into lowercase
    text=text.lower()
    # remove special charecter and numbers
    text=re.sub(r'[^a-zA-Z0-9+#\s]',' ',text)
    # remove extra space
    text=re.sub(r'\s+',' ',text)
    return text.strip()

from email.message import EmailMessage
import ssl
import smtplib
import os
from dotenv import load_dotenv
from scraper import scraper_products

load_dotenv()

email_sender = os.environ.get('EMAIL_SENDER')
email_password = os.environ.get('EMAIL_PASSWORD')
email_recievers = ['modtager1@gmail.com', 'modtager2@gmail.com'] #modtagerne af mailen indsættes her

def email(reciever, products):
    subject = 'Nyeste produkter og priser'

    html = """
    <html>
        <body style="font-family: Arial, sans-serif; line-height: 1.6;">
            <h2 style="color: #333;">🌀 Nyeste produkt annoncer</h2>
    """



    for product in products:
        html += f"""
        <div style="background-color: #fff; border: 1px solid #ddd; border-radius: 8px; padding: 15px; margin-bottom: 20px; display: flex; align-items: center;">
            <img src="{product['image']}" alt="Billede" style="width: 120px; height: auto; border-radius: 5px; margin-right: 20px;">
            <div>
                <a href="{product['link']}" target="_blank" 
                   style="margin: 0; font-size: 16px; text-decoration: none; color: #0066cc;">
                   <strong>{product['name']}</strong>
                </a>
                <p style="margin: 5px 0; color: #555;">💰 <strong>{product['price']} kr</strong></p>
                <p style="margin: 0; color: #777;">📍 {product['place']}</p>
                <p style="margin: 0; color: #777;">{product['date']}</p>
            </div>
        </div>
        """


    html += """
            <p style="font-size: 12px; color: #aaa;">Mail genereret automatisk med DBA-scraperen 🛠</p>
        </body>
    </html>
    """

    em = EmailMessage()
    em['From'] = email_sender
    em['To'] = reciever
    em['Subject'] = subject
    em.set_content("HTML visning ikke tilgængelig.")
    em.add_alternative(html, subtype='html')

    context = ssl.create_default_context()

    with smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context) as smtp:
        smtp.login(email_sender, email_password)
        smtp.send_message(em)

if __name__ == "__main__":
    products = scraper_products()
    for receiver in email_recievers:
        email(receiver, products)

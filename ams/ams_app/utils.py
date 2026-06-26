
import requests
import base64
from datetime import datetime
from django.conf import settings


# GET ACCESS TOKEN
def get_access_token():

    consumer_key = settings.CONSUMER_KEY
    consumer_secret = settings.CONSUMER_SECRET

    api_url = (
        "https://sandbox.safaricom.co.ke/"
        "oauth/v1/generate"
        "?grant_type=client_credentials"
    )

    try:
        response = requests.get(
            api_url,
            auth=(consumer_key, consumer_secret)
        )

        print("TOKEN STATUS:",
              response.status_code)

        print("TOKEN RESPONSE:",
              response.text)

        if response.status_code == 200:
            return response.json().get(
                "access_token"
            )

        return None

    except Exception as e:
        print("TOKEN ERROR:", e)
        return None


# STK PUSH
def stk_push(
    phone_number,
    amount,
    account_reference="Your Mpesa Has Been Used To Donate To Ambulance Service",
    transaction_desc="Ambulance Donation"
):

    access_token = get_access_token()

    if not access_token:
        return {
            "error":
            "Failed to get access token"
        }

    api_url = (
        "https://sandbox.safaricom.co.ke/"
        "mpesa/stkpush/v1/processrequest"
    )

    shortcode = (
        settings.BUSINESS_SHORTCODE
    )

    passkey = (
        settings.PASSKEY
    )

    timestamp = datetime.now().strftime(
        "%Y%m%d%H%M%S"
    )

    password_string = (
        shortcode +
        passkey +
        timestamp
    )

    password = base64.b64encode(
        password_string.encode()
    ).decode()

    headers = {
        "Authorization":
        f"Bearer {access_token}",
        "Content-Type":
        "application/json"
    }

    payload = {
        "BusinessShortCode":
        shortcode,

        "Password":
        password,

        "Timestamp":
        timestamp,

        "TransactionType":
        "CustomerPayBillOnline",

        "Amount":
        int(amount),

        "PartyA":
        phone_number,

        "PartyB":
        shortcode,

        "PhoneNumber":
        phone_number,

        "CallBackURL":
        settings.CALLBACK_URL,

        "AccountReference":
        account_reference,

        "TransactionDesc":
        transaction_desc,
    }

    try:

        response = requests.post(
            api_url,
            json=payload,
            headers=headers
        )

        print("STK STATUS:",
              response.status_code)

        print("STK RESPONSE:",
              response.text)

        try:
            return response.json()

        except:
            return {
                "error":
                "Invalid JSON response",
                "raw_response":
                response.text
            }

    except Exception as e:
        return {
            "error": str(e)
        }


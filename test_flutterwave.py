import os, uuid, requests
from dotenv import load_dotenv

load_dotenv()
payload = {
    "tx_ref": "jt-test-" + uuid.uuid4().hex[:10],
    "amount": "2000",
    "currency": "NGN",
    "redirect_url": "https://exam-sphere-seven.vercel.app/jamb/subscribe/verify/",
    "customer": {"email": "shehukasimu4@gmail.com", "name": "Test Student"},
    "customizations": {"title": "JAMB Tutor test"},
}
r = requests.post(
    "https://api.flutterwave.com/v3/payments", json=payload, timeout=20,
    headers={"Authorization": "Bearer " + os.environ["FLUTTERWAVE_SECRET_KEY"]},
)
print(r.status_code)
print(r.text)
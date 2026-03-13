import os
from twilio.rest import Client

class WhatsAppService:
    def __init__(self):
        self.account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        self.auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.client = Client(self.account_sid, self.auth_token)

    def send_alert(self, phone_number, message):
        """Send WhatsApp alert to user"""
        try:
            msg = self.client.messages.create(
                from_=os.getenv('TWILIO_WHATSAPP_NUMBER'),
                body=message,
                to=f'whatsapp:{phone_number}'
            )
            return {'status': 'sent', 'message_id': msg.sid}
        except Exception as e:
            return {'status': 'error', 'message': str(e)}

service = WhatsAppService()

def send_posture_alert(phone_number, alert_type):
    """Send posture alert via WhatsApp"""
    messages = {
        'poor_posture': 'Alert: Your posture needs correction. Sit straight!',
        'eye_strain': 'Alert: You might have eye strain. Take a break!',
        'long_session': 'Alert: You have been sitting for long. Take a walk!'
    }
    return service.send_alert(phone_number, messages.get(alert_type, 'Alert!'))

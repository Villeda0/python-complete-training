from interfaces.notification_service import NotificationService


class ConsoleNotificationService(NotificationService):
    def send(self, recipient: str, message: str) -> None:
        print(f"Notificación para {recipient}: {message}")

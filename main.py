
import random
from datetime import datetime, timezone

class IndustrialSystem:

    def __init__(self):
        self.running = False
        self.emergency = False
        self.fault = False

        self.speed = 20
        self.position = 0

        self.total = 0
        self.accepted = 0
        self.rejected = 0

        self.sensor = False
        self.product_ok = None
        self.events = []

    def log(self, message):
        self.events.insert(0, {
            "time": datetime.now(timezone.utc).isoformat(),
            "message": message
        })
        self.events = self.events[:100]

    def start(self):
        if self.emergency or self.fault:
            return False

        self.running = True
        self.log("Anlage gestartet")
        return True

    def stop(self):
        self.running = False
        self.log("Anlage gestoppt")

    def emergency_stop(self):
        self.running = False
        self.emergency = True
        self.log("NOT-AUS aktiviert")

    def motor_fault(self):
        self.running = False
        self.fault = True
        self.log("Motorstörung erkannt")

    def reset(self):
        self.running = False
        self.emergency = False
        self.fault = False
        self.log("System zurückgesetzt")

    def set_speed(self, speed):
        self.speed = max(10, min(30, speed))

    def step(self):
        if not self.running or self.emergency or self.fault:
            return

        self.position = min(100, self.position + self.speed)

        if self.position >= 50 and not self.sensor:
            self.sensor = True
            self.product_ok = random.random() < 0.85
            self.log("Produkt vom Sensor erkannt")

        if self.position >= 100:
            self.total += 1

            if self.product_ok:
                self.accepted += 1
                self.log("Produkt akzeptiert")
            else:
                self.rejected += 1
                self.log("Produkt aussortiert")

            self.position = 0
            self.sensor = False
            self.product_ok = None

    @property
    def quality_rate(self):
        if self.total == 0:
            return 0.0

        return self.accepted / self.total * 100

if __name__ == "__main__":
    system = IndustrialSystem()
    system.start()

    for _ in range(50):
        system.step()

    print("SMART INDUSTRIAL AUTOMATION")
    print("-" * 40)
    print(f"Produktion: {system.total}")
    print(f"Gutprodukte: {system.accepted}")
    print(f"Ausschuss: {system.rejected}")
    print(f"Qualitätsrate: {system.quality_rate:.1f}%")
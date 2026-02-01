from datetime import datetime

NON_ESSENTIAL = {'WASHING_MACHINE','OVEN'}

class ExpertSystem:
    def __init__(self, tariff_lookup=None):
        self.tariff_lookup = tariff_lookup if tariff_lookup else (lambda ts: 1.5 if 18 <= ts.hour <= 22 else 1.0)

    def should_delay(self, appliance, start_time, duration_minutes=60, user_override=False):
        if user_override:
            return ('RUN_NOW', 'User override set')
        tariff = self.tariff_lookup(start_time)
        if tariff > 1.25 and appliance in NON_ESSENTIAL:
            return ('DELAY', f'High tariff ({tariff}) and appliance non-essential')
        if appliance == 'AC' and start_time.hour < 6:
            return ('DELAY', 'AC outside recommended window')
        return ('RUN_NOW', 'No rule triggered')

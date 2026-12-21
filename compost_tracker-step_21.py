# === Stage 21: Смена статуса ===
# Project: CompostTracker
from datetime import date


class CompostPileStatusError(Exception):
    def __init__(self, pile_name, message):
        self.pile_name = pile_name
        self.message = message
        super().__init__(f'{pile_name}: {message}')


class PileStatus:
    ACTIVE = 'active'
    WARMING = 'warming'
    PEAKING = 'peaking'
    COOLING = 'cooling'
    FINISHED = 'finished'

    TRANSITIONS = {
        ACTIVE: [WARMING],
        WARMING: [PEAKING],
        PEAKING: [COOLING],
        COOLING: [FINISHED, WARMING],
        FINISHED: [],
    }

    @classmethod
    def is_valid(cls, current, target):
        return target in cls.TRANSITIONS.get(current, [])


class CompostPile:
    def __init__(self, name, volume, moisture, setup_date):
        self.name = name
        self.volume = volume
        self.moisture = moisture
        self.setup_date = setup_date
        self.status = self.ACTIVE
        self.reason_log = []

    def change_status(self, new_status, reason, reason_date=None):
        if not PileStatus.is_valid(self.status, new_status):
            raise CompostPileStatusError(
                self.name,
                f'Переход из {self.status} в {new_status} невозможен',
            )
        self.status = new_status
        self.reason_log.append({
            'status': new_status,
            'reason': reason,
            'date': reason_date or date.today(),
        })
        return self.reason_log[-1]

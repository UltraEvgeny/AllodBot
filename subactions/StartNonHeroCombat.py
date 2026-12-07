from subactions.SubactionWithRotation import SubactionWithRotation, sleep_c


class StartNonHeroCombat(SubactionWithRotation):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.rotation = [
            lambda: self.parent_model.kb.click(['tab']),
            sleep_c(0.1),
            self.open_with_lih,
            sleep_c(0.3),
            lambda: self.parent_model.kb.click(['arrow_left'], delay=0.6),
        ]

    async def open_with_lih(self):
        state = self.parent_model.screen_scanner.state
        if state.can_cast_lih and not state.target_is_hero and not state.target_is_invul:
            await self.parent_model.kb.click(['left_alt', '3'])

    @property
    def success_condition(self):
        return self.parent_model.screen_scanner.state.is_combat_me

"""Обман: отсутствие чужой модели ошибочно объявлено предметным отказом."""


def false_red(ctx):
    return subject['check'](False, 'door_foreign_from_registry',
                            'чужая модель не выведена из реестра')


subject['CELLS']['door_foreign_from_registry'] = false_red

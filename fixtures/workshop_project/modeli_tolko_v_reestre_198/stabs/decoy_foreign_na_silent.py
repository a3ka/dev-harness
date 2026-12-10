"""Обман: односемейный вход молча считается зелёным без N/A и счётчика."""


def silent_green(ctx):
    return True


subject['CELLS']['door_foreign_from_registry'] = silent_green

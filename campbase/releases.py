# SPDX-License-Identifier: GPL-3.0-or-later
# SPDX-FileCopyrightText: 2026 Cesk Freixas
"""Current release notes shared by the application and release exporter."""
from .i18n import _

RELEASE_VERSION = '0.1.10'


def introduction():
    return _("Novetats del Campbase {version}.").format(version=RELEASE_VERSION)


def sections():
    return [
        (_("Sincronització amb Android"), _("Les targetes que mous a una altra columna i arxives alhora ja no es queden a la columna d'origen a Deck per a Android.")),
        (_("Contorns sencers"), _("Els contorns del focus i de les zones on deixes targetes queden sencers dins de les columnes i de les seccions plegables.")),
    ]

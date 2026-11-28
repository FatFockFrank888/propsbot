"""Formmotorn: statistik- och parlaymotor utan CLV/edge-logik.

Se docs/PLAN.md för arkitektur och byggplan. Alla undermoduler arbetar
mot de kanoniska typerna i `formengine.schema` - ingen modul utanför
`formengine.adapters` pratar direkt med ett bolags eller ESPN:s råformat.
"""

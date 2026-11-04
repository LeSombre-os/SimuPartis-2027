# Pure extraction (no behavior change) from engine/simulator.py (solde_migratoire block).
# Source of truth: engine/simulator.py.

"""Migration (solde migratoire) helpers extracted from the simulator."""


def apply_migration(etat, params):
    etat["solde_migratoire"] = 176000 * (1 + params.get("immigration_quotas", 0))
    return etat


update_migration = apply_migration
compute_migration = apply_migration
migration_block = apply_migration
solde_migratoire_block = apply_migration

_apply_migration = apply_migration
_migration_block = apply_migration
_solde_migratoire_block = apply_migration

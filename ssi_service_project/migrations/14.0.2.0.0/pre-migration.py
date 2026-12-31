# Copyright 2023 OpenSynergy Indonesia
# Copyright 2023 PT. Simetri Sinergi Indonesia
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl).
import logging

from openupgradelib import openupgrade

_logger = logging.getLogger(__name__)


@openupgrade.migrate()
def migrate(env, version):
    """Backfill ``project.project`` name/code from their contract.

    For every ``project.project`` created by an auto-create-project
    contract, copy the contract's **Title**/**Reference** onto the
    project's ``name``/``code`` so pre-existing projects match the
    naming produced by :meth:`_prepare_project_data`.

    :param env: the migration environment
    :param version: previously installed module version; the
        decorator skips the script on a fresh install
    :return: nothing; updates ``project_project`` rows
    """
    rows = openupgrade.logged_query(
        env.cr,
        """
    UPDATE
        project_project pr
    SET
        name = sr.title,
        code = sr.name
    FROM service_contract sr
    WHERE
        pr.id = sr.project_id AND
        sr.auto_create_project IS true;
    """,
    )
    _logger.info("Updated name/code on %s project_project row(s).", rows)

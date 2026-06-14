from tools.inventory_tools import get_inventory_status
from tools.approval_tools import get_approval_status
from tools.ticket_tools import get_ticket_summary
from tools.user_tools import get_user_status


def get_dashboard():

    return f"""
=================================
ERP DASHBOARD
=================================

{get_user_status()}

---------------------------------

{get_approval_status()}

---------------------------------

{get_inventory_status()}

---------------------------------

{get_ticket_summary()}
"""
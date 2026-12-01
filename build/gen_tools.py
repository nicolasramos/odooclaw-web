#!/usr/bin/env python3
"""Generate build/tools.json from the odooclaw-mcp registry (server.py).

IA 9.1 A6: the tool catalogue is generated from the MCP registry, grouped
by domain. Re-run after the tool set changes:
  python3 build/gen_tools.py /path/to/odooclaw-mcp/src/odoo_mcp/server.py
"""
import ast, json, os, re, sys

DOMAINS = [
    ("accounting", "Accounting", re.compile(r"^(odoo_(create_vendor_bill|create_vendor_invoice|create_invoice|register_payment|register_invoice_payment|find_pending_invoices|get_invoice_summary|get_ar_ap_aging|get_tax_summary|get_financial_snapshot|create_journal_entry|post_journal_entry|reconcile_bank_line|find_unreconciled_bank_lines|suggest_bank_reconciliation|run_period_close_checks|validate_vendor_bill_duplicate|create_vendor_bill_from_ocr_validated|suggest_expense_account_and_taxes|create_expense_report|submit_expense_report|approve_expense))")),
    ("inventory", "Inventory and logistics", re.compile(r"^(odoo_(find_product|get_product_summary|get_product_stock|get_product_stock_context|get_product_supplier_info|get_stock_availability|get_stock_moves|get_location_stock_summary|get_stock_forecast|explain_stock_forecast|find_stock_locations|find_lot_serial|get_lot_traceability|check_lot_requirements|create_internal_transfer|find_internal_transfers|get_transfer_summary|prepare_internal_transfer|validate_transfer|apply_inventory_adjustment|prepare_inventory_adjustment|find_inventory_discrepancies|get_replenishment_suggestions|find_reordering_rules|get_logistics_capabilities|match_delivery_to_sale_order|match_receipt_to_purchase_order|match_vendor_bill_to_purchase_order|prepare_delivery_validation|validate_delivery|find_sale_deliveries|get_delivery_summary|prepare_receipt_validation|validate_receipt|find_purchase_receipts|get_receipt_summary|prepare_transfer_validation))")),
    ("purchasing", "Purchasing", re.compile(r"^(odoo_(create_purchase_order|find_purchase_order|get_purchase_order_summary|get_purchase_invoice_status|get_purchase_receipt_status|suggest_vendor_products|close_contract_line|create_contract_line|replace_contract_line))")),
    ("sales", "Sales and CRM", re.compile(r"^(odoo_(create_sale_order|confirm_sale_order|find_sale_order|get_sale_order_summary|create_invoice_from_sale_order|create_lead|create_helpdesk_ticket|create_helpdesk_ticket_from_partner|draft_ticket_email|create_calendar_event))")),
    ("projects", "Projects and tasks", re.compile(r"^(odoo_(create_task|find_task|find_tasks_for_user|find_my_tasks|get_task_stats|update_task|update_task_status|log_task_timesheet|log_timesheet|find_missing_timesheets|suggest_timesheet_from_attendance|find_attendance|check_in|check_out|get_my_today_summary))")),
    ("workforce", "Workforce and expenses", re.compile(r"^(odoo_(create_activity|list_pending_activities|mark_activity_done|close_activity_with_reason|create_activity_summary|notify_pending_actions))")),
    ("views", "Views, reports and migrations", re.compile(r"^(odoo_(find_views_by_model|get_view_by_xmlid|preview_view_patch|propose_view_patch|validate_view_patch|visualize_view_patch|apply_view_patch_safe|rollback_patch_safe|test_view_compilation|assist_view_migration|batch_assist_view_migration|scan_view_migration_issues|preview_report_patch|propose_report_patch|validate_report_patch|visualize_report_patch|apply_report_patch_safe|assist_report_migration|batch_assist_report_migration|scan_report_migration_issues|get_report_template))")),
]
CORE = re.compile(r"^(odoo_(search|read|search_read|create|create_record|write|update_by|run_action|invoke_action|attach_file_to_chat|find_partner|get_partner_summary|get_record_summary|get_model_schema|get_capabilities|get_odoo_models|get_resource_chatter_summary|get_resource_record_summary|post_chatter_message))$|^find_tools$")
INTERNAL = {"get_odoo_client", "get_model_schema", "reset_allowed_models_cache"}

def domain_of(name):
    if name in INTERNAL:
        return None
    for key, label, rx in DOMAINS:
        if rx.match(name):
            return (key, label)
    if CORE.match(name):
        return ("core", "Core records")
    return ("other", "More tools")

def main():
    if len(sys.argv) != 2:
        sys.exit("usage: gen_tools.py <server.py>")
    src = open(sys.argv[1], encoding="utf-8").read()
    tree = ast.parse(src)
    tools = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            decs = [ast.unparse(d) for d in node.decorator_list]
            if any(d.startswith("mcp.tool") for d in decs):
                doc = ast.get_docstring(node) or ""
                first = doc.strip().splitlines()[0].strip() if doc.strip() else ""
                tools[node.name] = first
    # unique names only (a redefinition shadows the earlier one)
    groups = {}
    for name, desc in sorted(tools.items()):
        d = domain_of(name)
        if not d:
            continue
        groups.setdefault(d, []).append({"name": name, "desc": desc})
    out = {
        "count": len(tools),
        "domains": [
            {"key": k, "label": label, "count": len(v), "tools": v}
            for (k, label), v in groups.items()
        ],
    }
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools.json")
    json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"wrote {path}: {len(tools)} unique tools in {len(groups)} domains")

if __name__ == "__main__":
    main()

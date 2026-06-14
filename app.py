import gradio as gr

from chatbot import get_response

from tools.inventory_tools import get_inventory_status
from tools.approval_tools import get_approval_status
from tools.ticket_tools import get_ticket_summary


def chat(message, history):

    return get_response(message)


with gr.Blocks(
    theme=gr.themes.Monochrome(),
    title="iBOS ERP AI Support Agent"
) as demo:

    gr.Markdown(
        """
# 🤖 iBOS ERP AI Support Agent

ERP Training • Support • Automation
"""
    )

    with gr.Row():

        # SIDEBAR

        with gr.Column(scale=1):

            gr.Markdown("## Quick Actions")

            approval_btn = gr.Button("📋 Approval Status")

            inventory_btn = gr.Button("📦 Inventory")

            ticket_btn = gr.Button("🎫 Tickets")

            gr.Button("👤 User Status")

            gr.Button("💰 Sales Report")

            gr.Button("🏭 Supplier Request")

        # CHAT

        with gr.Column(scale=3):

            chatbot = gr.ChatInterface(
                fn=lambda msg, history: get_response(msg),
                type="messages"
            )

    gr.Markdown("---")

    with gr.Row():

        approval_box = gr.Textbox(
            label="Approval Panel",
            lines=5
        )

        inventory_box = gr.Textbox(
            label="Inventory Panel",
            lines=5
        )

        ticket_box = gr.Textbox(
            label="Ticket Panel",
            lines=5
        )

    approval_btn.click(
        fn=get_approval_status,
        outputs=approval_box
    )

    inventory_btn.click(
        fn=get_inventory_status,
        outputs=inventory_box
    )

    ticket_btn.click(
        fn=get_ticket_summary,
        outputs=ticket_box
    )

demo.launch()
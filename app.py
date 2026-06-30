import gradio as gr
import os

from prompts import SYSTEM_PROMPT
from utils import generate_phishing_email

def generate(scenario_text: str) -> str:
    """Main function called by Gradio interface."""
    if not scenario_text.strip():
        return "Please describe your organization and the type of phishing test you want."
    return generate_phishing_email(scenario_text, SYSTEM_PROMPT)

# Example scenarios (clickable in the UI)
examples = [
    "I work at a small tech startup called CloudSync. Our domain is cloudsync.io. I need a credential harvesting email that looks like it's from our IT department asking employees to verify their password due to a security update.",
    "My organization is FinCorp, a finance company with domain fincorp.com. Generate a social engineering email that appears to come from the CEO, requesting urgent wire transfer details. Include a warning that the email is a simulation.",
    "We are a healthcare provider (MediCare Associates, domain medicare.org). Create a malware attachment test: an email pretending to be a patient records update from a partner lab, with a malicious .docm file.",
]

description = """
## VerifyMe – Phishing Simulation Generator

Generate realistic but harmless phishing emails for security awareness training.
Describe your organization, domain, and the type of vulnerability you want to test (credential harvesting, malware attachment, social engineering).
The result includes a visible watermark and tracking identifiers for internal use.
"""

interface = gr.Interface(
    fn=generate,
    inputs=gr.Textbox(
        label="Describe your phishing test scenario",
        placeholder="e.g. Domain: example.com, Company Type: Tech, Target Vulnerability: credential harvesting",
        lines=4,
    ),
    outputs=gr.Textbox(label="Generated Phishing Email", lines=12),
    title="VerifyMe",
    description=description,
    examples=examples,
    allow_flagging="never",
)

if __name__ == "__main__":
    interface.launch()
# idk
# nudge
# works
# works
# good enough

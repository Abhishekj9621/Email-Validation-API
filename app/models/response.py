from pydantic import BaseModel
from typing import List, Optional

class EmailResponse(BaseModel):
    email: str
    syntax_valid: bool
    domain_valid: bool
    mx_records: List[str]
    smtp_reachable: Optional[bool] = None
    mailbox_status: Optional[str] = None
    overall_status: str

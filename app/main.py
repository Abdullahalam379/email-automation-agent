import utils.transport
import utils.session
from gmail import get_gmail_service
from graph import email_graph

service = get_gmail_service()

email_graph.invoke(
    {
        "service": service,
        "email": {},
        "category": "",
        "reply": "",
    }
)



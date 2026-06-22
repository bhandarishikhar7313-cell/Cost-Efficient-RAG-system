from utils import chunk_text

sample = """
Employees receive 26 weeks maternity leave.

Employees receive 15 days sick leave annually.

All expense reimbursements must be approved by finance.
"""

chunks = chunk_text(
    sample,
    50,
    10
)

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i}")
    print(chunk)
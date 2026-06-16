#official MCP python SDK - makes it easy to define tools 
# the sdk will generate tool json schema for us and pass it to the LLM 
#SDK - gives access to inbrowser debugger to make sure the server is working as expected 
from mcp.server.fastmcp import FastMCP

import json
from pydantic import Field

from mcp.server.fastmcp.prompts import base
#create our MCP sever for us with just one line of code 
mcp = FastMCP("DocumentMCP", log_level="ERROR")

#collection of documents that will exist only in memory 
docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}


# take in the id(key-document name) and return the value(document content) corresponding to it
#all this will be taken by python SDk and generate JSON schema for us
@mcp.tool(
    name="document_read",
    description="Read the document and return that as a string." #usually very clear description so that LLM can easily choose between tools 
)
#actual tool function - used when ever we require to run the tool
def read_doc(
    doc_id:str = Field(description="Id of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not in documents")
    
    return docs[doc_id]


@mcp.tool(
    name="document_edit",
    description="Read through the document and change the content with the new content." #usually very clear description so that LLM can easily choose between tools 
)
#actual tool function - used when ever we require to run the tool
def edit_doc(
    doc_id:str = Field(description="Id of the document to edit"),
    old_str:str = Field(description="The text to be replaced, should exactly match the string, including white spaces"),
    new_str:str = Field(description="The text to replace the old one with ")

):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not in documents")
    
    docs[doc_id] = docs[doc_id].replace(old_str,new_str)

#a resource to return all doc id's
#route handler 
@mcp.resource(
    "docs://documents",
    mime_type="appliccation/json" # resource can retunr any type of data # this is a hint to the client what is gonna be retuned 

)
def list_docs() -> list[str]:
    # return list(docs.keys()) # python sdk will turn into a string 
    return json.dumps(list(docs.keys()))

@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain" # resource can retunr any type of data # this is a hint to the client what is gonna be retuned 

)
def fetch_doc(doc_id:str) -> str:
    if doc_id not in docs:
        raise ValueError(" doc id not found")
    
    return docs[doc_id] 

# Write a prompt to rewrite a doc in markdown format
@mcp.prompt(
    name='format',
    description='Rewrite the content of the document in markdown format'
)

def format_document(
    doc_id:str =Field(description='id of the document to format')
    ) -> list[base.Message]:
    prompt = f"""
    Your goal is to reformat a document to be written with markdown syntax. 
    The id of the document you need to reformat is:
    <document_id>
    {doc_id}
    </docucment_id>

    Add in headers, bullet points, table, etc as needed. Use the edit document tool to edit the document. 

    """
    return [
        base.UserMessage(prompt)
        
    ]

# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")



#to make sure the server run perfectly, invoke the inspector module using the following command 
# mcp dev mcp_server.py 

# uv run mcp dev mcp_server.py   

# sudo lsof -i :6274 | awk 'NR>1 {print $2}' | xargs kill -9

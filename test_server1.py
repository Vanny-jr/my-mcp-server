import pytest
from inline_snapshot import snapshot
from mcp import Client
from mcp.types import CallToolResult, TextContent, ReadResourceResult, TextResourceContents


from server1 import mcp as bookshop

@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.fixture
async def client():
    async with Client(bookshop, raise_exceptions=True) as c:
        yield c

    
@pytest.mark.anyio
async def test_search_book_by(client: Client):
    # Call the search book with the title of the book
    result = await client.call_tool("search_book", {"query": "Dune"})

    result.meta = None

    assert result == snapshot(
        CallToolResult(
            content=[TextContent(type="text", text="Dune")],
            structured_content={"result": ["Dune"]}
        )
    )

@pytest.mark.anyio
async def test_get_author(client: Client):
    # Call the get author with the title of the book
    result = await client.call_tool("get_author", {"title": "Dune"})

    result.meta = None

    assert result == snapshot(
        CallToolResult(
            content=[TextContent(type="text", text="Frank Herbert")],
            structured_content={"result": "Frank Herbert"},
        )
    )


@pytest.mark.anyio
async def test_get_author_missing_book(client: Client):
    result = await client.call_tool("get_author", {"title": "dune"})
    
    result.meta = None

    assert result == snapshot(
        CallToolResult(
            content=[TextContent(type="text", text="Error executing tool get_author: No book titled 'dune' in the catalog.")], is_error=True)
    )


@pytest.mark.anyio
async def test_read_catalog_titles(client: Client):
    # Act: Read the resource by its exact URI
    result = await client.read_resource("catalog://titles")

    # Clean: Clear all the server metadata
    result.meta = None

    #Asset: Verfiy the returned URi, mime_type, and sorted text
    assert result == snapshot(
        ReadResourceResult(
            contents=[
                TextResourceContents(
                    uri="catalog://titles",
                    mime_type="text/plain",
                    text="Dune\nNeuromancer\nThe Left Hand of Darkness",
                )
            ]
        )
    )
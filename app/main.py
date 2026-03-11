import strawberry
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from .schema import Query, Mutation
from .database import init_db

schema = strawberry.Schema(query=Query, mutation=Mutation)

graphql_app = GraphQLRouter(schema=schema)

app = FastAPI()

app.include_router(graphql_app, prefix="/graphql")

init_db()
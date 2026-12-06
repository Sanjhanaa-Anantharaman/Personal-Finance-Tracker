/accounts
POST
201
422 for bad input

/accounts
GET
200
will return empty list if nothing is there

/accounts/{account_id}
GET
200
404 the id is not found

/accounts/{account_id}
DELETE
200
404 the id is not found

/accounts/{account_id}/transactions
POST
201
404 the account is not the user's
422 for bad input

/transactions
GET
200
query parameters: date_from, date_to, category_id, limit

/transactions/{transaction_id}
GET
200
404
query parameters: date_from, date_to, category_id, limit

/transactions/{transaction_id}
PATCH - to change category ONLY
200
404
422

auth_register
login
statement upload
analytics and budget

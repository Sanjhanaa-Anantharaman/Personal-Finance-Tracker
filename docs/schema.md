money out - negative
mopney in - positive

statement - bank
date
particulars
withdrawls
deposit
balance

upi app exports type - signed
date
time
particulars
type
amount
status

credit card style - signed
date
desc
amount
ref no

Differences
in bank statement, withdrawls means - and deposit is +
in upi, type determines sign

if i download same statement for my bank from the app and upi app, what do i do?
import only 1 source per bank account
use bank statement
use upi if wallet

TABLES

Users
ID - sting, Primary Key
Email - string, Unique, Not Null
password_hashed - string, not null
created_at - timestamp, default current timestamp

Accounts
ID - string, Primary Key
User_ID - string, Foreign Key (Users.ID), Not Null
Name - string, Not Null
bank name - string, Not Null
created_at - timestamp, default current timestamp

Categories
ID - string, Primary Key
User_ID - string, Foreign Key (Users.ID) nullable because of default categories available for each user
Name - string, Not Null

Transactions
ID - sting, Primary Key
account_id - string, Foreign Key (Accounts.ID), Not Null
booked_date - date, Not Null
amount - integer, Not Null
description - string, Not Null
merchant - string, nullable
category_id - string, Foreign Key (Categories.ID), nullable
category_source - string, nullable (Rule, ML or user)
balance - integer, nullable (upi statements may not have balance)
dedupe_hash - string, Not Null, unique (to stop same transaction from being added twice)
created_at - default current timestamp

Deleting an account will delete transactions
Deleting cateogry will set it to null in transactions

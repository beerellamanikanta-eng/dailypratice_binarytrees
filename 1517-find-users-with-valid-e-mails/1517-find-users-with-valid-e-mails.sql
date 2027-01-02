SELECT
    user_id,
    name,
    mail
FROM Users
WHERE
    mail COLLATE Latin1_General_100_BIN2
    LIKE '[a-zA-Z]%'
    AND mail COLLATE Latin1_General_100_BIN2
    NOT LIKE '%[^a-zA-Z0-9_.@-]%'
    AND mail COLLATE Latin1_General_100_BIN2
    LIKE '%@leetcode.com'
    AND mail COLLATE Latin1_General_100_BIN2
    NOT LIKE '%@%@%';
/* Write your T-SQL query statement below */
SELECT 
       user_id,
       upper(left(name,1))+lower(substring(name,2,len(name))) as name
FROM 
     Users
order by user_id asc

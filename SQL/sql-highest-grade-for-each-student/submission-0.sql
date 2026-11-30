-- Write your query below
with max_score as (
select student_id, Max(score) as score
from exam_results
group by student_id
)

select 
r1.student_id, 
Min(r2.exam_id) as exam_id,
r1.score
from max_score r1
inner join exam_results r2
on r1.student_id = r2.student_id and r1.score = r2.score
group by r1.student_id, r1.score
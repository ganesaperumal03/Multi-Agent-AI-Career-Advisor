from crewai import Crew, Process
from tasks.skill_tasks import skill_extraction_task
from tasks.market_tasks import market_research_task
from tasks.gap_tasks import skill_gap_task
from tasks.roadmap_tasks import roadmap_generation_task

from crewai import Crew, Process
from tasks.skill_tasks import skill_extraction_task
from tasks.market_tasks import market_research_task
from tasks.gap_tasks import skill_gap_task
from tasks.roadmap_tasks import roadmap_generation_task


def run_career_analysis(resume_text: str):
    """
    Run the full career analysis pipeline
    """

    # Step 1 — Skill Extraction
    skill_task = skill_extraction_task(resume_text)

    # Step 2 — Market Research
    market_task = market_research_task()
    market_task.context = [skill_task]

    # Step 3 — Skill Gap Analysis
    gap_task = skill_gap_task()
    gap_task.context = [skill_task, market_task]

    # Step 4 — Roadmap Generation
    roadmap_task = roadmap_generation_task()
    roadmap_task.context = [gap_task]

    crew = Crew(
        agents=[
            skill_task.agent,
            market_task.agent,
            gap_task.agent,
            roadmap_task.agent
        ],
        tasks=[
            skill_task,
            market_task,
            gap_task,
            roadmap_task
        ],
        process=Process.sequential,
        verbose=True
    )

    # Run crew
    crew.kickoff()

    # Extract outputs
    skills_output = str(skill_task.output) if skill_task.output else ""
    market_output = str(market_task.output) if market_task.output else ""
    gap_output = str(gap_task.output) if gap_task.output else ""
    roadmap_output = str(roadmap_task.output) if roadmap_task.output else ""

    print("\n" + "="*60)
    print("MARKET RESEARCH OUTPUT")
    print("="*60)
    print(market_output)



    return {
        "skills_analysis": skills_output,
        "market_analysis": market_output,
        "skill_gap": gap_output,
        "roadmap": roadmap_output
    }
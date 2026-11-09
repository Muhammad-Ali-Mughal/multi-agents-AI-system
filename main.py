from src.pipelines.pipelines import run_research_pipeline

import utils.transport
import utils.session
topic = "The impact of artificial intelligence on modern healthcare"

if __name__ == "__main__":
    run_research_pipeline(topic)

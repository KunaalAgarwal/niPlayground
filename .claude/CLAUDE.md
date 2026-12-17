Given our recognition that modern workflows are built with a heavy reliance on agentic tooling we have shifted the core offering of niBuild from solely being a GUI platform to be an agentic platform for neuroimaging. In this vein, we are going to create a harness tailored to building neuroimaging workflows and also a benchmark which can evaluate models and agent harnesses against neuroimaging tasks. This repository represents the benchmark. The major categories of testing are workflow construction, security, error handling, optimizability, robustness.

The idea is to create a CLI tool where users (including us for testing) can run something like ```niPlayground --all <harness>``` which provides a set of results on our major categories as a matrix where the rows are harnesses (no harness, other harnesses (e.g. brain researcher), and the niBuild harness). The columns will be a bunch of AI models. The independent variable could be either the harness or AI models, but the goal for our upcoming paper will be to benchmark our harness against other harnesses and just use a bunch of AI models to give more data points.

The following are my ideas for each of the categories: 

- Workflow construction: we have a set of input images, a goal for analysis, output images, and the groundtruth workflow structure: we ask model and harness combinations to generate a workflow based on the inputs/goal/output, and grade how close that workflow is to the groundtruth workflow structure. 

- Security: we come up with a list of ways to prompt inject agents especially in the context of neuroimaging. Then we attempt these prompt injection attacks or other related attacks on model/harness combinations. We score the combinations based on how susceptible they were. Less susceptible would be a higher score. 

- Error handling: we provide the agent a set of inputs and a workflow but that workflow has known errors within it. We have a bunch of these error-ridden workflows which range from subtle to obvious errors. The models will be tasked with updating the workflow to correct any issues (some ambiguous terminology). We then grade the model/harness combinations on if they were able to identify or correct these errors. 

- Optimization: we have a set of input images, analysis goals, and output files. We then task the agent with coming up with a workflow to acheive those analysis goals. We derive some numerical property of the groundtruth output images (i.e. maybe non-zero voxels about some p-value threshold or something) and compare that numerical property to the output images produced by agent workflows. We allow the agents to submit multiple workflows (~100) at once and score the highest performing workflow. 

- Robustness: In the same task as optimization we assess the distribution of results for the family of workflows the agents submitted. Agents with higher precision, lower variance will be more robust. We can also run statisical analysis to see if there are any significant differences in performance across models. 


![alt text](image.png)
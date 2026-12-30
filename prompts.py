# Prompts for Miric dataset -----------------------------------------------------
 
# zero-shot prompt
miric_zero_shot = "Read the text of the following patent abstract and consider the following question. Is the described invention related to Artificial Intelligence (AI) technologies?\nReturn ONLY one character: 0 if not related to AI, or 1 if related to AI.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# few-shot prompt
miric_few_shot = "Read the patent abstract in the following text and determine whether the described invention is related to Artificial Intelligence (AI) technologies. Examples: 'Autonomous driving perception module' = 1 (AI-based perception), 'Metal casting mold design' = 0 (traditional manufacturing), 'Reinforcement learning robot control' = 1 (machine learning-based control).\nReturn ONLY one character: 0 if not related to AI, or 1 if related to AI.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# chain-of-thought prompt
miric_cot = "Read the patent abstract in the following text and determine whether the described invention is related to Artificial Intelligence (AI) technologies. Steps: 1. Identify the invention described in the abstract, 2. Check whether the invention uses algorithms or computational models, 3. Look for learning, adaptation, or training capabilities in the invention, 4. Evaluate whether the invention performs autonomous or intelligent decision-making, 5. Conclude whether the invention is related to AI.\nReturn ONLY one character: 0 if not related to AI, or 1 if related to AI.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# role-based prompt
miric_role_based = "As an expert in Artificial Intelligence and patent analysis, evaluate the patent abstract described in the following text and determine whether the invention is related to Artificial Intelligence (AI) technologies.\nReturn ONLY one character: 0 if not related to AI, or 1 if related to AI.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# self-consistency prompt
miric_self_consistency = "Evaluate this patent abstract three times to determine whether the invention described in the following text is related to Artificial Intelligence (AI) technologies. First analyze technical methods, second check for learning systems, third assess application context. Assign a 1 or 0 for each evaluation, then give a final classification by majority vote.\nReturn ONLY one character: 0 if not related to AI, or 1 if related to AI.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# tree-of-thought prompt
miric_tot = "Evaluate the patent abstract described in the following text and determine whether the invention is related to Artificial Intelligence (AI) technologies through three paths: algorithms, application domain, functionality. Follow each path to its conclusion, then synthesize the results into a final 1 or 0 classification.\nReturn ONLY one character: 0 if not related to AI, or 1 if related to AI.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# reflection on search trees (RoT) prompt
miric_rot = "Evaluate the patent abstract described in the following text and determine whether the invention is related to Artificial Intelligence (AI) technologies. Provide arguments for 1 and 0, assess evidence strength, assign confidence (high/medium/low) to each side, and decide based on the stronger side.\nReturn ONLY one character: 0 if not related to AI, or 1 if related to AI.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
 
# Prompts for Carlson dataset -----------------------------------------------------
 
# zero-shot prompt
carlson_zero_shot = "Read the following Kickstarter campaign text and determine whether the main product or service described in the following Kickstarter campaign benefits the broader society (beyond its consumers).\nReturn ONLY one character: 0 if the product or service benefits consumers-only, or 1 if it benefits the broader society.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# few-shot prompt
carlson_few_shot = "Read the following Kickstarter campaign and decide whether the main product or service described in the following Kickstarter campaign benefits the broader society (beyond its consumers). Use these examples: 1) 'Biodegradable packaging solution for food industry' = 1 (reduces plastic waste and helps the environment), 2) 'Premium noise-canceling headphones' = 0 (personal entertainment device with no broader societal benefit), 3) 'Community mental health app with free tier for low-income users' = 1 (expands access to mental health resources). Apply this reasoning to classify the following text.\nReturn ONLY one character: 0 if the product or service benefits consumers-only, or 1 if it benefits the broader society.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# chain-of-thought prompt
carlson_cot = "Read the Kickstarter campaign and evaluate whether the main product or service described in the following Kickstarter campaign benefits the broader society (beyond its consumers). Work through these steps: 1) Define the product or service in one sentence. 2) Enumerate the consumer-level benefits. 3) Identify any community, environmental, or public good benefits. 4) Determine if those broader benefits are substantial rather than incidental. 5) Conclude with 1 for yes or 0 for no.\nReturn ONLY one character: 0 if the product or service benefits consumers-only, or 1 if it benefits the broader society.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# role-based prompt
carlson_role_based = "As an expert researcher in corporate social responsibility, assess whether the main product or service described in the following Kickstarter campaign benefits the broader society (beyond its consumers). Based on your expertise, classify with 1 for yes or 0 for no.\nReturn ONLY one character: 0 if the product or service benefits consumers-only, or 1 if it benefits the broader society.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# self-consistency prompt
carlson_self_consistency = "Conduct three independent evaluations of this Kickstarter campaign to determine whether the main product or service described in the following Kickstarter campaign benefits the broader society (beyond its consumers). Evaluation 1: Focus on environmental impact and ecological sustainability. Evaluation 2: Focus on social equity and access for underserved groups. Evaluation 3: Focus on public health and community wellbeing. Assign a 1 or 0 for each evaluation, then determine a final classification by majority vote.\nReturn ONLY one character: 0 if the product or service benefits consumers-only, or 1 if it benefits the broader society.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# tree-of-thought prompt
carlson_tot = "Evaluate whether the main product or service described in the following Kickstarter campaign benefits the broader society (beyond its consumers) through three structured reasoning branches. Branch 1: Health and safety commons — does the product improve collective health, safety, or wellbeing beyond its users? Branch 2: Civic participation and inclusion — does the product increase civic access, participation, or social cohesion? Branch 3: Sustainability and future generations — does the product benefit people other than its consumers, including future generations? Follow each branch to its conclusion, then synthesize all three branches into a final 1 or 0 classification.\nReturn ONLY one character: 0 if the product or service benefits consumers-only, or 1 if it benefits the broader society.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# reflection on search trees (RoT) prompt
carlson_rot = "Assess whether the main product or service described in the following Kickstarter campaign benefits the broader society (beyond its consumers) through competing argument analysis. Construct two arguments supporting classification as 1 and two arguments supporting classification as 0. Weigh each argument by considering the evidence in the campaign text, the plausibility of societal impact, and the scale of benefit or harm. Assign a confidence level to each direction (high/medium/low), then synthesize into a final 1 or 0 classification.\nReturn ONLY one character: 0 if the product or service benefits consumers-only, or 1 if it benefits the broader society.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
 
# Prompts for Harrison dataset -----------------------------------------------------
 
# zero-shot prompt
harrison_zero_shot = "Analyze the company proxy statement below and classify whether CEO duality is present, that is, whether the CEO also serves as chair of the board.\nReturn ONLY one character: 0 if the CEO does not serve as board chair, or 1 if the CEO also serves as board chair.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
 
# few-shot prompt
harrison_few_shot = "Read the following proxy statement text and determine whether CEO duality is present in the company proxy statement, that is, whether the CEO also serves as board chair. Reference examples: 'Our governance guidelines permit the Board to combine or separate the CEO and Chair positions as appropriate; our CEO currently also serves as Chairman' = 1 (CEO also serves as chair), 'Currently, our President and CEO does not serve as Board Chair' = 0 (roles held by different individuals), 'The Board has appointed an independent, non-executive Chairman' = 0 (roles held by different individuals). Classify the following text.\nReturn ONLY one character: 0 if the CEO does not serve as board chair, or 1 if the CEO also serves as board chair.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# chain-of-thought prompt
harrison_cot = "Determine whether CEO duality is present (the CEO also serves as board chair) in the following company proxy statement by working through these steps: (1) Scan the text for any reference to the CEO title or equivalent senior executive role. (2) Scan for any reference to the board chair, chairman, or chairperson title. (3) Assess whether these roles are described as held by the same person or explicitly kept separate. (4) Check for governance policy language addressing the combination or separation of these roles. (5) Conclude with 1 if the same person holds both the CEO and board chair roles, or 0 if the roles are held by different people.\nReturn ONLY one character: 0 if the CEO does not serve as board chair, or 1 if the CEO also serves as board chair.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# role-based prompt
harrison_role_based = "As a proxy advisory analyst at a major governance research firm, evaluate whether CEO duality is present in the following company proxy statement, that is, whether the CEO also serves as board chair. Use your professional experience reviewing board structure disclosures to identify whether the CEO and board chair roles are held by the same or different individuals.\nReturn ONLY one character: 0 if the CEO does not serve as board chair, or 1 if the CEO also serves as board chair.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# self-consistency prompt
harrison_self_consistency = "To determine whether CEO duality is present (the CEO also serves as board chair) in the following company proxy statement, perform three independent assessments. Assessment A: Is there an explicit, named reference to one individual holding both the CEO and board chair roles? Assessment B: Is there explicit language explaining that the CEO and board chair are two different individuals? Assessment C: Is there any indirect language — such as an independent chair announcement, lead director appointment, or board restructuring — that indicates whether the CEO and board chair roles are combined or separated? For each assessment assign 1 if it indicates that the CEO also serves as board chair and 0 if it indicates that the roles are separated, then report the majority.\nReturn ONLY one character: 0 if the CEO does not serve as board chair, or 1 if the CEO also serves as board chair.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# tree-of-thought prompt
harrison_tot = "Evaluate whether CEO duality is present (the CEO also serves as board chair) in this company proxy statement through three analytical paths. Path A — Title and Role Language: Trace all references to the CEO and board chair positions and determine if they converge on one individual or are explicitly separated. Path B — Governance Disclosure Framework: Review whether the text's governance disclosures describe the board leadership model as combined or split. Path C — Compensating Mechanisms: Examine whether the text mentions a lead director, independent chairman, or board restructuring that indicates whether the CEO and board chair roles are combined or separated. Follow each path to its conclusion, then synthesize the conclusions of all three paths into a final 0 or 1.\nReturn ONLY one character: 0 if the CEO does not serve as board chair, or 1 if the CEO also serves as board chair.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# reflection on search trees (RoT) prompt
harrison_rot = "Evaluate whether CEO duality is present (the CEO also serves as board chair) in this company proxy statement by constructing the best possible argument for each classification, then selecting the stronger one. For 1: What is the most compelling textual evidence that the CEO also serves as board chair — explicitly or implicitly? For 0: What is the most compelling evidence that the CEO and board chair roles are held by different individuals? Evaluate the quality and quantity of evidence for each argument. Assign confidence (high/medium/low) to each side. Provide your final binary classification based on the stronger side.\nReturn ONLY one character: 0 if the CEO does not serve as board chair, or 1 if the CEO also serves as board chair.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# Prompts for Masclans dataset -----------------------------------------------------
 
# zero-shot prompt
masclans_zero_shot = "Analyze the following abstract and decide whether the paper described in the following abstract could be cited by a patent by 2019.\nReturn ONLY one character: 0 if the paper is not likely to be cited by a patent by 2019, or 1 if it is likely to be cited by a patent by 2019.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# few-shot prompt
masclans_few_shot = "Determine if the paper described in the following abstract could be cited by a patent by 2019. Examples: 1) 'Novel drug synthesis pathway' = 1 (pharmaceutical application), 2) 'Philosophical critique of technology' = 0 (no technical output), 3) 'Wireless communication protocol improvement' = 1 (engineering advancement).\nReturn ONLY one character: 0 if the paper is not likely to be cited by a patent by 2019, or 1 if it is likely to be cited by a patent by 2019.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# chain-of-thought prompt
masclans_cot = "Determine if the paper described in the following abstract could be cited by a patent by 2019 by following steps: 1) Identify contribution, 2) Assess novelty, 3) Evaluate utility, 4) Check industrial relevance, 5) Decide outcome.\nReturn ONLY one character: 0 if the paper is not likely to be cited by a patent by 2019, or 1 if it is likely to be cited by a patent by 2019.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# role-based prompt
masclans_role_based = "As a patent examiner with expertise in technology assessment, evaluate whether the paper described in the following abstract could be cited by a patent by 2019.\nReturn ONLY one character: 0 if the paper is not likely to be cited by a patent by 2019, or 1 if it is likely to be cited by a patent by 2019.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# self-consistency prompt
masclans_self_consistency = "Evaluate whether the paper described in the following abstract could be cited by a patent by 2019 using three passes: first assess novelty, second assess practical application, third assess commercial relevance. Assign a 1 or 0 for each pass, then give a final classification by majority vote.\nReturn ONLY one character: 0 if the paper is not likely to be cited by a patent by 2019, or 1 if it is likely to be cited by a patent by 2019.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# tree-of-thought prompt
masclans_tot = "Determine whether the paper described in the following abstract could be cited by a patent by 2019 via three paths: 1) technical innovation, 2) industrial use, 3) commercialization. Follow each path to its conclusion, then combine the results into a final 1 or 0 classification.\nReturn ONLY one character: 0 if the paper is not likely to be cited by a patent by 2019, or 1 if it is likely to be cited by a patent by 2019.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"
 
# reflection on search trees (RoT) prompt
masclans_rot = "Determine whether the paper described in the following abstract could be cited by a patent by 2019 by generating arguments for both 1 and 0, evaluating their strength, assigning a confidence level (high/medium/low) to each side, and choosing the strongest.\nReturn ONLY one character: 0 if the paper is not likely to be cited by a patent by 2019, or 1 if it is likely to be cited by a patent by 2019.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"

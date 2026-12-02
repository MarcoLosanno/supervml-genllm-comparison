
# Prompts for Miric dataset -----------------------------------------------------

# zero-shot prompt
miric_zero_shot = "Read the text of the following patent abstract and consider the following question. Is the described invention related to Artificial Intelligence (AI) technologies?\nReturn ONLY one character: 0 if not related to AI, or 1 if related to AI. Do not write anything else (no words, no punctuation, no explanation).\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"

# few-shot prompt
miric_few_shot = "Read the patent abstract in the following text and determine whether the described invention is related to Artificial Intelligence (AI) technologies. Examples: 'Autonomous driving perception module' = 1 (AI-based perception), 'Metal casting mold design' = 0 (traditional manufacturing), 'Reinforcement learning robot control' = 1 (machine learning-based control).\nReturn ONLY one character: 0 if not related to AI, or 1 if related to AI.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"

# Prompts for Carlson dataset -----------------------------------------------------

# zero-shot prompt
carlson_zero_shot = "Read the following Kickstarter campaign text and determine whether the main product or service described in the following Kickstarter campaign benefits the broader society (beyond its consumers).\nReturn ONLY one character: 0 if the product or service benefits consumers-only, or 1 if it benefits the broader society.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"

# few-shot prompt
carlson_few_shot = "Read the following Kickstarter campaign and decide whether the main product or service described in the following Kickstarter campaign benefits the broader society (beyond its consumers). Use these examples: 1) 'Biodegradable packaging solution for food industry' = 1 (reduces plastic waste and helps the environment), 2) 'Premium noise-canceling headphones' = 0 (personal entertainment device with no broader societal benefit), 3) 'Community mental health app with free tier for low-income users' = 1 (expands access to mental health resources). Apply this reasoning to classify the following text.\nReturn ONLY one character: 0 if the product or service benefits consumers-only, or 1 if it benefits the broader society.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"

# Prompts for Harrison dataset -----------------------------------------------------

# zero-shot prompt
harrison_zero_shot = "Analyze the company proxy statement below and classify whether CEO duality is referred to. This includes any reference to the CEO serving as chair, or commentary on whether the roles are combined or separated.\nReturn ONLY one character: 0 if CEO duality is not referred to, or 1 if CEO duality is referred to.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"

# few-shot prompt
harrison_few_shot = "Read the following proxy statement text and determine whether CEO duality is referred to in the company proxy statement. Reference examples: 'Our governance guidelines permit the Board to combine or separate the CEO and Chair positions as appropriate' = 1 (explicit policy on duality), 'Currently, our President and CEO does not serve as Board Chair' = 1 (explicit statement on role separation implies discussion of duality), 'The company proposes to amend its equity incentive plan to increase the share reserve' = 0 (equity plan amendment with no role structure reference). Classify the following text.\nReturn ONLY one character: 0 if CEO duality is not referred to, or 1 if CEO duality is referred to.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"

# Prompts for Masclans dataset -----------------------------------------------------

# zero-shot prompt
masclans_zero_shot = "Analyze the following abstract and decide whether the paper described in the following abstract could be cited by a patent of 2020.\nReturn ONLY one character: 0 if the paper is not likely to be cited by a patent of 2020, or 1 if it is likely to be cited by a patent of 2020.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"

# few-shot prompt
masclans_few_shot = "Determine if the paper described in the following abstract could be cited by a patent of 2020. Examples: 1) 'Novel drug synthesis pathway' = 1 (pharmaceutical application), 2) 'Philosophical critique of technology' = 0 (no technical output), 3) 'Wireless communication protocol improvement' = 1 (engineering advancement).\nReturn ONLY one character: 0 if the paper is not likely to be cited by a patent of 2020, or 1 if it is likely to be cited by a patent of 2020.\nDo NOT write anything else.\n\nText:\n{text}\n\nAnswer:"


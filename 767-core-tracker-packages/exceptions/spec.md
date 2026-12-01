# `spec` does not apply

No behavior change: every command does and prints what it did before, and no file wfctl reads or writes changes name or shape. No significant design decision: contexts-are-packages already decided that each shared package gets its own folder, and the domain page's Shared packages table already names core and tracker and what each holds; this change carries that out. No ownership change: the five modules move into the packages the page already gives them, and nothing moves between core, tracker, and the contexts.

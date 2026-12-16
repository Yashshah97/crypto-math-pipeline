class PipelineStage:
    """Base stage for the pipeline."""
    def __init__(self):
        pass

    def run(self, data):
        raise NotImplementedError


class PrimeNumbersGenerator(PipelineStage):
    """
    Generates prime numbers up to a given limit.

    :param int limit: The upper bound for generating primes.
    """
    def __init__(self, limit):
        self.limit = limit
        super().__init__()

    def run(self, data):
        return [i for i in range(2, self.limit + 1) if all(i % j != 0 for j in range(2, int(i ** 0.5) + 1))]


class ModularArithmetic(PipelineStage):
    """
    Applies modular arithmetic to a list of numbers.

    :param int modulus: The modulus value.
    """
    def __init__(self, modulus):
        self.modulus = modulus
        super().__init__()

    def run(self, data):
        return [x % self.modulus for x in data]


class Pipeline:
    """A multi-stage pipeline with checkpointing and resume support."""
    def __init__(self):
        self.stages = []
        self.checkpoint = {}

    def add_stage(self, stage):
        self.stages.append(stage)

    def run(self, data, checkpoint=None):
        if checkpoint is not None:
            self.load_checkpoint(checkpoint)
        result = data
        for stage in self.stages:
            result = stage.run(result)
            self.save_checkpoint()
        return result

    def load_checkpoint(self, checkpoint):
        self.checkpoint = checkpoint

    def save_checkpoint(self):
        self.checkpoint['data'] = self.stages[-1].run(self.stages[-2].run(self.checkpoint.get('data', [])))

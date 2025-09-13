import yaml

class DecisionEngine:
    def __init__(self, flow_path):
        with open(flow_path) as f:
            self.flow = yaml.safe_load(f)
        self.nodes = {n['id']: n for n in self.flow['nodes']}

    def evaluate(self, answers):
        # answers: dict field->value
        node = self.nodes[1]
        while node:
            if node['type'] == 'choice':
                val = answers.get(node['field'])
                next_id = None
                for opt, nid in node['options'][0].items():
                    pass
                # simplified: real code will map options to next nodes properly
                # at end, gather outcome_laws
                break

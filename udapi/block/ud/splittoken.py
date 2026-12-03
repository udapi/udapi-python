"""
Block ud.SplitToken will split a given token into multiple tokens.
"""
from udapi.core.block import Block
import re
import logging


class SplitToken(Block):
    """
    Split a token into two or more. A MISC attribute is used to mark the tokens
    that should be split. (The attribute may have been set by an annotator or
    by a previous block that tests the specific conditions under which splitting
    is desired.) Multiword tokens are currently not supported: The node to be
    split cannot belong to a MWT. Note that the result will not be a MWT either
    (use the block ud.AddMwt if that is desired). There will be simply a new
    attribute SpaceAfter=No, possibly accompanied by CorrectSpaceAfter=Yes
    (indicating that this was an error in the source text).
    """

    def __init__(self, misc_name='SplitToken', correct_space=True, mark=False, **kwargs):
        """
        Args:
        misc_name: name of the MISC attribute that can trigger the splitting
            default: SplitToken
            The value of the attribute should indicate where to split the token.
            It should be a string that is identical to node.form except that
            there is one or more spaces where the token should be split.
        correct_space: there should have been a space delimiting the tokens in
            the text. After splitting, add CorrectSpaceAfter=Yes to MISC.
        mark: add ToDo=CheckSplit to MISC after splitting the node. Some
            annotations, such as the syntactic relations, may have to be edited
            manually, and this is the way to find such positions.
        """
        super().__init__(**kwargs)
        self.misc_name = misc_name
        self.correct_space = correct_space
        self.mark = mark

    def process_node(self, node):
        """
        The SplitToken (or equivalent) attribute in MISC will trigger action.
        Either the current node will be split to multiple nodes and the
        attribute will be removed from MISC, or a warning will be issued that
        the splitting cannot be done and the attribute will stay in MISC. Note
        that multiword token lines and empty nodes are not even scanned for
        the attribute, so if it is there, it will stay there but no warning
        will be printed.
        """
        value = node.misc[self.misc_name]
        if value == '':
            return
        if node.multiword_token:
            logging.warning(f"MISC {self.misc_name} cannot be used if the node belongs to a multiword token.")
            node.misc['Bug'] = 'SplittingTokenNotSupportedHere'
            return
        # Verify that the value of the MISC attribute can be used as specification
        # of the split.
        if re.match(r'^\s', value) or re.search(r'\s$', value) or re.search(r'\s\s', value):
            logging.warning(f"MISC {self.misc_name} is '{value}'; leading spaces, trailing spaces or multiple consecutive spaces are not allowed.")
            node.misc['Bug'] = f'{self.misc_name}BadValue'
            return
        if re.search(r'\s', node.form):
            logging.warning(f"MISC {self.misc_name} cannot be used with nodes whose forms contain a space (here '{node.form}').")
            node.misc['Bug'] = 'SplittingTokenNotSupportedHere'
            return
        if re.sub(r' ', '', value) != node.form:
            logging.warning(f"MISC {self.misc_name} value '{value}' does not match the word form '{node.form}'.")
            node.misc['Bug'] = f'{self.misc_name}BadValue'
            return
        # Make sure that deps (if present) are deserialized before we add any
        # new node. Otherwise the parent references in them will become invalid.
        if node.deps:
            self.deserialize_deps(node)
        # Do the split.
        space_after = node.misc['SpaceAfter']
        forms = value.split(' ')
        # Optionally, SplitTokenMorpho in MISC can have the morphological annotation
        # of the new tokens. For example:
        # SplitTokenMorpho=LEMMA=popisovat\tUPOS=VERB\tFEATS=Aspect=Imp\\pMood=Ind\\pNumber=Sing\\pPerson=3\\pPolarity=Pos\\pTense=Pres\\pVerbForm=Fin\\pVoice=Act
        if node.misc['SplitTokenMorpho'] != '':
            morphoblocks = [''] + node.misc['SplitTokenMorpho'].split(' ')
            del node.misc['SplitTokenMorpho']
        else:
            morphoblocks = ['' for x in forms]
        node.form = forms[0]
        if self.mark:
            node.misc['ToDo'] = 'CheckSplit'
        last_node = node
        for form, morpho in zip(forms[1:], morphoblocks[1:]):
            last_node.misc['SpaceAfter'] = 'No'
            if self.correct_space:
                last_node.misc['CorrectSpaceAfter'] = 'Yes'
            lemma = form
            upos = node.upos
            feats = str(node.feats)
            xpos = node.xpos
            if morpho != '':
                cols = morpho.split('\\t')
                for c in cols:
                    colname, value = c.split('=', 1)
                    if colname == 'LEMMA':
                        lemma = value
                    elif colname == 'UPOS':
                        upos = value
                    elif colname == 'FEATS':
                        feats = re.sub(r'\\p', '|', value)
                    elif colname == 'XPOS':
                        xpos = value
                    else:
                        logging.fatal(f"c = {c}")
            new_node = node.create_child(form=form, lemma=lemma, upos=upos, feats=feats, xpos=xpos, deprel='dep')
            new_node.shift_after_node(last_node)
            if node.deps:
                new_node.deps = [{'parent': node, 'deprel': 'dep'}]
            if self.mark:
                new_node.misc['ToDo'] = 'CheckSplit'
            last_node = new_node
        last_node.misc['SpaceAfter'] = space_after
        del node.misc[self.misc_name]

    def deserialize_deps(self, node):
        """
        Deserializes deps of all nodes in the current tree. This is needed if
        we intend to insert a new node in the tree, and it must be done before
        we shift the new node to its position, otherwise deserialization will
        not yield the correct result. Node._raw_deps contains ords of parent
        nodes, which will no longer be valid. In fact, they should be updated
        in Node._shift_before_ord() but that is not yet implemented correctly.
        """
        nodes = node.root.descendants_and_empty
        for n in nodes:
            _ = n.deps

"""
Block UnfixFixed restructures selected fixed expressions. Currently focuses
on Spanish and Catalan AnCora, and Spanish GSD. Calling other blocks afterwards
is advisable to restore validity of the data:

udapy -s ud.UnfixFixed ud.FixLeaf ud.FixOblToNmod ud.FixPunct copy_to_enhanced=1

Author: Dan Zeman
"""
from udapi.core.block import Block

class UnfixFixed(Block):
    """
    Looks for selected fixed multiword expressions and transforms them to
    a consistent annotation (typically avoiding the fixed relation).
    """

    # The following are sometimes tagged ADP NOUN NOUN, sometimes ADP ADJ NOUN.
    # The latter is correct, although less frequent. In some cases, the ADJ
    # slot is in fact a DET: todo, toda, cualquier, una; tota, totes, una.
    adp_adj_noun = [
        'a buenas horas',
        'a buen seguro',
        'a corto plazo',
        'a duras penas',
        'a largo plazo',
        'a medio plazo',
        'a primera vista',
        'a toda costa',
        'a toda prisa',
        'a todo pasto',
        'a viva voz',
        'con toda normalidad',
        'de buena voluntad',
        'de buen grado',
        'de cualquier forma',
        'de igual modo',
        'de mala fe',
        'de mala manera',
        'de ninguna manera',
        'de nuevo cuño',
        'de otro lado',
        'de poca monta',
        'de puta madre',
        'de segunda mano',
        'de todas formas',
        'de todas maneras',
        'de todos modos',
        'de una vez',
        'en gran medida',
        'en gran parte',
        'por otra parte',
        'por otro lado',
        # Catalan
        'a grans trets',
        'amb prou feines',
        'de tota manera',
        'de totes maneres',
        "d' una banda",
        'en certa manera',
        'en gran mesura'
    ]

    adp_det_adj_noun = [
        'a el mismo tiempo',
        # Catalan
        'a el mateix temps',
    ]

    adp_det_noun = [
        'a el acecho',
        'a el alimón',
        'a el azar',
        'a el cabo',
        'a el contado',
        'a el contrario',
        'a el descubierto',
        'a el detalle',
        'a el día',
        'a el fin',
        'a el final',
        'a el hilo',
        'a el inicio',
        'a el instante',
        'a el lado',
        'a el margen',
        'a el máximo',
        'a el momento',
        'a el principio',
        'a el ralentí',
        'a el respecto',
        'a el revés',
        'a el tiempo',
        'a el unísono',
        'a la baja',
        'a la cabeza',
        'a la carrera',
        'a la deriva',
        'a la desesperada',
        'a la inversa',
        'a la larga',
        'a la ligera',
        'a la par',
        'a la perfección',
        'a la postre',
        'a la redonda',
        'a la sazón',
        'a la torera',
        'a la vez',
        'a lo mejor',
        'a lo sumo',
        'a sus anchas',
        'a su vez',
        'de el revés',
        'de el todo',
        'de ese modo',
        'de lo contrario',
        'en la práctica',
        'en sus trece',
        'en un santiamén',
        'por aquel entonces',
        'por lo tanto',
        'sobre la marcha',
        # Catalan
        'a el capdavall',
        'a el capdavant',
        'a el contrari',
        'a el davant',
        'a el descobert',
        'a el final',
        'a el voltant',
        "a l' alça",
        'a la llarga',
        'a la perfecció',
        'a la vegada',
        'a les fosques',
        "a l' inrevés",
        "a l' instant"
    ]

    adp_noun = [
        'a bofetadas',
        'a borbotones',
        'a bordo',
        'a caballo',
        'a cambio',
        'a causa',
        'a centenares',
        'a ciegas',
        'a conciencia',
        'a continuación',
        'a contrapié',
        'a costa',
        'a dedo',
        'a diario',
        'a distancia',
        'a domicilio',
        'a escarramanchones',
        'a escondidas',
        'a flote',
        'a fondo',
        'a granel',
        'a gritos',
        'a gusto',
        'a mano',
        'a medias',
        'a mediodía',
        'a menudo',
        'a muerte',
        'a pie',
        'a pique',
        'a plazos',
        'a priori',
        'a propósito',
        'a prueba',
        'a pulso',
        'a punto',
        'a ratos',
        'a regañadientes',
        'a sabiendas',
        'a salvo',
        'a secas',
        'a solas',
        'a tiempo',
        'a tientas',
        'a tiros',
        'a tope',
        'a través',
        'a ultranza',
        'a veces',
        'como consecuencia',
        'como mínimo',
        'con creces',
        'con fervor',
        'con frecuencia',
        'con todo',
        'de acuerdo',
        'de antemano',
        'de arrastre',
        'de bruces',
        'de calle',
        'de carrerilla',
        'de cerca',
        'de costumbre',
        'de entrada',
        'de espaldas',
        'de evidencia',
        'de facto',
        'de fondo',
        'de frente',
        'de golpe',
        'de guardia',
        'de hecho',
        'de churro',
        'de inmediato',
        'de lado',
        'de largo',
        'de lejos',
        'de lleno',
        'de maravilla',
        'de menos',
        'de moda',
        'de momento',
        'de nada',
        'de nuevo',
        'de oficio',
        'de oídas',
        'de paso',
        'de pega',
        'de pie',
        'de plano',
        'de pronto',
        'de recibo',
        'de repente',
        'de rodillas',
        'de seguro',
        'de servicio',
        'de siempre',
        'de sobra',
        'de sobras',
        'de súbito',
        'de todo',
        'de veras',
        'de verdad',
        'de vuelta',
        'desde entonces',
        'desde luego',
        'en absoluto',
        'en alto',
        'en alza',
        'en armas',
        'en blanco',
        'en boga',
        'en breve',
        'en broma',
        'en cabeza',
        'en cambio',
        'en candelero',
        'en común',
        'en concreto',
        'en condiciones',
        'en conjunto',
        'en consecuencia',
        'en cuanto',
        'en diagonal',
        'en diferido',
        'en directo',
        'en efectivo',
        'en efecto',
        'en entredicho',
        'en esencia',
        'en especial',
        'en evidencia',
        'en exclusiva',
        'en falso',
        'en fin',
        'en forma',
        'en guardia',
        'en línea',
        'en marcha',
        'en masa',
        'en medio',
        'en nada',
        'en paralelo',
        'en parte',
        'en pedazos',
        'en picado',
        'en plantilla',
        'en principio',
        'en privado',
        'en profundidad',
        'en público',
        'en realidad',
        'en regla',
        'en retirada',
        'en ridículo',
        'en seco',
        'en secreto',
        'en seguida',
        'en serio',
        'en silencio',
        'en solitario',
        'en suspenso',
        'en tanto',
        'en teoría',
        'en total',
        'en tromba',
        'en vano',
        'en vilo',
        'en vísperas',
        'en vivo',
        'en volandas',
        'en zigzag',
        'entre tanto',
        'hasta tanto',
        'in extremis',
        'para colmo',
        'para nada',
        'per cápita',
        'por ahí',
        'por ahora',
        'por añadidura',
        'por casualidad',
        'por cierto',
        'por completo',
        'por consiguiente',
        'por cuanto',
        'por desgracia',
        'por ejemplo',
        'por encima',
        'por ende',
        'por escrito',
        'por eso',
        'por favor',
        'por fin',
        'por fortuna',
        'por igual',
        'por otro',
        'por separado',
        'por sorpresa',
        'por supuesto',
        'por tanto',
        'por unanimidad',
        'sin ambages',
        'sin duda',
        'sin embargo',
        'sin embago',
        'si embargo',
        'sin embargp',
        'sobre todo',
        # Catalan
        'a bord',
        'a cappella',
        'a cavall',
        'a continuació',
        'a favor',
        'a fons',
        'a granel',
        'a part',
        'a penes',
        'a peu',
        'a punt',
        'a soles',
        'a ull',
        'a ultrança',
        'a vegades',
        'contra natura',
        "d' acord",
        'de bracet',
        'de butxaca',
        'de cop',
        'de debò',
        'de fet',
        'de genolls',
        'de llarg',
        'de moment',
        "d' entrada",
        "d' època",
        'de seguida',
        'de segur',
        'de sobres',
        'de sobte',
        'de vegades',
        'en acabat',
        'en breu',
        'en canvi',
        'en comú',
        'en comunitat',
        'en concret',
        'en consciència',
        'en contacte',
        'en contra',
        'en contrast',
        'en curs',
        'en curt',
        'en definitiva',
        'en dubte',
        'en efecte',
        'en efectiu',
        'en fals',
        'en general',
        'en massa',
        'en miniatura',
        'en paral·lel',
        'en part',
        'en particular',
        'en picat',
        'en positiu',
        'en principi',
        'en privat',
        'en realitat',
        'en solitari',
        'en suspens',
        'en teoria',
        'en vida',
        'en vigílies',
        'en vigor',
        'en viu',
        'per ara',
        'per cert',
        'per contra',
        'per exemple',
        'per favor',
        'per sota',
        'per unanimitat',
        'sens dubte'
    ]

    # Similar to ADP ADJ NOUN, but here the adjective follows the noun.
    adp_noun_adj = [
        'a puerta cerrada',
        'a tiro limpio',
        'de capa caída',
        'en líneas generales',
        # Catalan
        'en línia recta',
        'pel cap baix'
    ]

    adp_noun_adp = [
        'a base de',
        'a bordo de',
        'a caballo entre',
        'a cambio de',
        'a cargo de',
        'a causa de',
        'a comienzos de',
        'a condición de',
        'a consecuencia de',
        'a consecuencias de',
        'a costa de',
        'a cuenta de',
        'a diferencia de',
        'a efectos de',
        'a excepción de',
        'a expensas de',
        'a falta de',
        'a favor de',
        'a fin de',
        'a final de',
        'a finales de',
        'a fin de',
        'a fines de',
        'a fuerza de',
        'a golpe de',
        'a instancias de',
        'a jucio de',
        'a juicio de',
        'a largo de',
        'a manos de',
        'a mediados de',
        'a medida que',
        'a merced de',
        'a mitad de',
        'a modo de',
        'a nombre de',
        'a petición de',
        'a principio de',
        'a principios de',
        'a propósito de',
        'a prueba de',
        'a punto de',
        'a raíz de',
        'a razón de',
        'a sabiendas de',
        'a tenor de',
        'a través de',
        'como consecuencia de',
        'con carácter de',
        'con miras a',
        'con motivo de',
        'con objeto de',
        'con ocasión de',
        'con respecto a',
        'con tal de',
        'con vistas a',
        'de acuerdo a',
        'de acuerdo con',
        'de acuerdo en',
        'de cara a',
        'de forma que',
        'de manera de',
        'de manera que',
        'de manos de',
        'de mediados de',
        'de modo que',
        'de parte de',
        'de principios de',
        'en alusión a',
        'en aras de',
        'en atención a',
        'en ausencia de',
        'en base a',
        'en busca de',
        'en búsqueda de',
        'en calidad de',
        'en caso de',
        'en colaboración con',
        'en compañía de',
        'en comparación con',
        'en comunión con',
        'en concepto de',
        'en condiciones de',
        'en conformidad con',
        'en contra de',
        'en contraposición a',
        'en cuestión de',
        'en desacuerdo con',
        'en detrimento de',
        'en dirección a',
        'en espera de',
        'en favor de',
        'en forma de',
        'en función de',
        'en lugar de',
        'en manos de',
        'en materia de',
        'en medio de',
        'en memoria de',
        'en mitad de',
        'en nombre de',
        'en opinión de',
        'en parte por',
        'en poder de',
        'en pos de',
        'en presencia de',
        'en previsión de',
        'en pro de',
        'en recuerdo de',
        'en referencia a',
        'en relación a',
        'en relación con',
        'en representación de',
        'en señal de',
        'en solidaridad con',
        'en sustitución de',
        'en torno a',
        'en torno de',
        'en vez de',
        'en vías de',
        'en virtud de',
        'en vísperas de',
        'en vista de',
        'por boca de',
        'por cuenta de',
        'por efecto de',
        'por espacio de',
        'por falta de',
        'por medio de',
        'por motivo de',
        'por parte de',
        # Catalan
        "a banda d'",
        'a banda de',
        'a base de',
        "a canvi d'",
        'a canvi de',
        'a canvi que',
        "a càrrec d'",
        'a càrrec de',
        "a causa d'",
        'a causa de',
        'a causa que',
        "a conseqüència d'",
        'a conseqüència de',
        'a cop de',
        "a costa d'",
        'a costa de',
        "a diferència d'",
        'a diferència de',
        'a excepció de',
        "a falta d'",
        'a falta de',
        "a favor d'",
        'a favor de',
        "a fi d'",
        'a fi de',
        'a finals de',
        'a fi que',
        'a iniciativa de',
        'a instàncies de',
        'a mans de',
        'amb independència de',
        "amb motiu d'",
        'amb motiu de',
        'a mercè de',
        'a mesura que',
        'a mitjan de',
        'a mitjans de',
        "a part d'",
        'a part de',
        "a petició d'",
        'a petició de',
        'a primers de',
        'a propòsit de',
        'a proposta de',
        "a punt d'",
        'a punt de',
        "a raó d'",
        'a raó de',
        'a suggeriment de',
        'a tall de',
        "a través d'",
        'a través d',
        'a través de',
        'de cara a',
        'de forma que',
        'de mans de',
        'en al·lusió a',
        'en atenció a',
        'en base a',
        "en cas d'",
        'en cas de',
        'en cas que',
        'en col·laboració amb',
        "en companyia d'",
        'en companyia de',
        'en comparació a',
        "en comptes d'",
        'en comptes de',
        "en concepte d'",
        'en concepte de',
        'en confluència amb',
        'en consonància amb',
        'en contacte amb',
        'en contra de',
        'en coordinació amb',
        'en detriment de',
        'en direcció a',
        'en favor de',
        "en funció d'",
        'en funció de',
        'en honor de',
        "en lloc d'",
        'en lloc de',
        "en mans d'",
        'en mans de',
        "en matèria d'",
        'en matèria de',
        'en memòria de',
        'en motiu de',
        "en nom d'",
        'en nom de',
        'en ocasió de',
        'en pro de',
        "en qualitat d'",
        'en qüestió de',
        'en referència a',
        'en relació a',
        'en relació amb',
        'en resposta a',
        'en solidaritat amb',
        "en virtut d'",
        'en virtut de',
        'en vista de',
        'pels voltants de',
        "pels volts d'",
        'pels volts de',
        'per boca de',
        "per causa d'",
        'per compte de',
        "per culpa d'",
        'per culpa de',
        "per mitjà d'",
        'per mitjà de',
        'per molt que',
        'per obra de',
        "per part d'",
        'per part de',
        'per sota de'
    ]

    adp_det_noun_adp = [
        'a el abrigo de',
        'a el borde de',
        'a el cabo de',
        'a el comienzo de',
        'a el contrario de',
        'a el filo de',
        'a el final de',
        'a el frente de',
        'a el inicio de',
        'a el lado de',
        'a el límite de',
        'a el margen de',
        'a el objeto de',
        'a el parecer de',
        'a el respecto de',
        'a el servicio de',
        'a el término de',
        'a el tiempo que',
        'a la espera de',
        'a la hora de',
        'a la mitad de',
        'a la par que',
        'a la vez que',
        'a la vista de',
        'a la vuelta de',
        'a lo largo de',
        'con el fin de',
        'con el objetivo de',
        'con el objeto de',
        'con el propósito de',
        'con la condición de',
        'en el caso de',
        'en el puesto de',
        'en la línea de',
        'en la medida en',
        'en la medida que',
        'en lo concerniente a',
        # Catalan
        'a el cap de',
        "a el capdavant d'",
        'a el capdavant de',
        'a el costat de',
        "a el marge d'",
        'a el marge de',
        "a el voltant d'",
        'a el voltant de',
        'a la vegada que',
        'a la vora de',
        "a l' entorn de",
        "a l' hora d'",
        "a l' hora de",
        "a l' ombra d'",
        "amb el propòsit d'",
        "amb la col·laboració de",
        'amb la finalitat de',
        "amb la intenció d'",
        'amb la intenció de',
        "amb l' objecte de",
        "amb l' objectiu d'",
        "amb l' objectiu de",
        'de la mà de',
        'en el camp de',
        'en el cas de',
        'en el cas que',
        "en el marc d'",
        'en el marc de',
        "en l' àmbit de",
        'en la mesura que'
    ]

    # More peculiar: it means "after all".
    adp_det_noun_cconj_adp_det_noun = [
        'a el fin y a el cabo',
        # Catalan
        'a el cap i a la fi'
    ]

    # We include ADJ ADP in ADV ADP (both can be advmod).
    adv_adp = [
        'abajo de',
        'acerca de', # except when modifying quantity
        'afuera de',
        'allá de',
        'alrededor de', # except when modifying quantity
        'amén de',
        'anteriormente a',
        'antes de',
        'aparte de',
        'cerca de', # except when modifying quantity
        'conforme a',
        'contrario a',
        'debajo de',
        'delante de',
        'dentro de',
        'después de',
        'detrás de',
        'encima de',
        'enfrente de',
        'frente a',
        'fuera de',
        'lejos de',
        'luego de',
        'ya desde',
        # Catalan
    ]

    adv_adv = [
        'ahora bien',
        'así mismo',
        'asi mismo',
        'aun así',
        'aún así',
        'cuando menos',
        'cuando mucho',
        'cuanto antes',
        'cuanto menos',
        'más bien',
        'menos mal',
        'nada más',
        'na más',
        'tan siquiera',
        'tan sólo',
        'tan solo',
        # Catalan
    ]

    det_x = [
        'lo mismo',
        'un algo',
        'una vez',
        'un poco',
        'un poquito',
        'un tanto',
        # Catalan
        'una mica',
        'una vegada',
        'un cop'
    ]

    noun_adp = [
        'cara a',
        'caso de',
        'gracias a',
        'mar de',
        'mediados de',
        'merced a',
        'miles de',
        'vez que',
        # Catalan
        'cap a',
        'cara a',
        'cas que',
        'fruit de',
        "fruit d'",
        'gràcies a',
        'respecte a',
        'respecte de',
        "respecte d'",
        'voltant a'
    ]

    noun_adp_noun = [
        'cara a cara',
        'codo a codo',
        'día a día',
        'mano a mano',
        'paso a paso',
        'poco a poco',
        'una a una',
        'una por una',
        'uno a uno',
        # Catalan
        'ara com ara',
        'poc a poc',
    ]

    verb_adp = [
        'acabar de',
        'acostumbrar a',
        'cesar de',
        'comenzar a',
        'decidir a',
        'dedicar a',
        'dejar de',
        'empezar a',
        'entrar a',
        'haber que',
        'ir a',
        'llegar a',
        'pasar a',
        'tener que',
        'venir a',
        'volver a'
    ]

    def is_on_list(self, list_of_expressions, n_words, node, fixed_children):
        """
        Common function to check whether the current node together with its
        fixed children constitute an expression of a given length, present on
        a given list.
        """
        if len(fixed_children) != n_words-1:
            return False
        for e in list_of_expressions:
            # It would be more efficient to precompute this for each list but
            # this block will be used for one-time cleanup, so I don't care so
            # much.
            words = e.split(' ', maxsplit = n_words)
            if len(words) != n_words:
                continue
            # The current node can be identified by its lemma or by lowercased
            # form; we use the lemma for backward compatibility. The subsequent
            # nodes cannot be identified by lemma because they can be inflected.
            if node.lemma != words[0] and node.form.lower() != words[0]:
                continue
            ok = True
            for n, w in zip(fixed_children, words[1:]):
                if n.form.lower() != w:
                    ok = False
                    break
            if ok:
                return True
        return False

    def is_adp_adj_noun(self, node, fixed_children):
        return self.is_on_list(self.adp_adj_noun, 3, node, fixed_children)

    def is_adp_det_adj_noun(self, node, fixed_children):
        return self.is_on_list(self.adp_det_adj_noun, 4, node, fixed_children)

    def is_adp_det_noun(self, node, fixed_children):
        return self.is_on_list(self.adp_det_noun, 3, node, fixed_children)

    def is_adp_noun(self, node, fixed_children):
        return self.is_on_list(self.adp_noun, 2, node, fixed_children)

    def is_adp_noun_adj(self, node, fixed_children):
        return self.is_on_list(self.adp_noun_adj, 3, node, fixed_children)

    def is_adp_noun_adp(self, node, fixed_children):
        return self.is_on_list(self.adp_noun_adp, 3, node, fixed_children)

    def is_adp_det_noun_adp(self, node, fixed_children):
        return self.is_on_list(self.adp_det_noun_adp, 4, node, fixed_children)

    def is_adp_det_noun_cconj_adp_det_noun(self, node, fixed_children):
        return self.is_on_list(self.adp_det_noun_cconj_adp_det_noun, 7, node, fixed_children)

    def is_adv_adp(self, node, fixed_children):
        return self.is_on_list(self.adv_adp, 2, node, fixed_children)

    def is_adv_adv(self, node, fixed_children):
        return self.is_on_list(self.adv_adv, 2, node, fixed_children)

    def is_det_x(self, node, fixed_children):
        return self.is_on_list(self.det_x, 2, node, fixed_children)

    def is_noun_adp(self, node, fixed_children):
        return self.is_on_list(self.noun_adp, 2, node, fixed_children)

    def is_noun_adp_noun(self, node, fixed_children):
        return self.is_on_list(self.noun_adp_noun, 3, node, fixed_children)

    def is_verb_adp(self, node, fixed_children):
        return self.is_on_list(self.verb_adp, 2, node, fixed_children)

    def reattach(self, child, parent, deprel):
        """
        Takes care of both basic and enhanced dependency, assuming that they
        are always identical (which is true for non-empty nodes in AnCora).
        """
        child.parent = parent
        child.deprel = deprel
        if child.deps:
            child.deps[0]['parent'] = parent
            child.deps[0]['deprel'] = deprel

    def process_node(self, node):
        fixed_children = [x for x in node.children if x.udeprel == 'fixed']
        if len(fixed_children) > 0:
            if node.lemma == 'a' and node.udeprel == 'obj' and len(fixed_children) == 1:
                # Occasionally the annotator decided that an animate direct object with "a" must be fixed: "a barberos". That's wrong.
                self.reattach(fixed_children[0], node.parent, 'obj')
                self.reattach(node, fixed_children[0], 'case')
                node.feats['ExtPos'] = ''
            elif self.is_adp_noun(node, fixed_children):
                deprel = 'obl' if node.udeprel in ['advmod', 'cc', 'mark', 'case'] else node.deprel
                if deprel == 'obl' and node.parent.upos in ['NOUN', 'PRON', 'PROPN'] and node.parent.udeprel in ['nsubj', 'obj', 'iobj', 'obl', 'vocative', 'dislocated', 'expl', 'nmod']:
                    deprel = 'nmod'
                self.reattach(fixed_children[0], node.parent, deprel)
                self.reattach(node, fixed_children[0], 'case')
                node.feats['ExtPos'] = ''
            elif self.is_adp_det_adj_noun(node, fixed_children):
                deprel = 'obl' if node.udeprel in ['advmod', 'cc', 'mark', 'case'] else node.deprel
                if deprel == 'obl' and node.parent.upos in ['NOUN', 'PRON', 'PROPN'] and node.parent.udeprel in ['nsubj', 'obj', 'iobj', 'obl', 'vocative', 'dislocated', 'expl', 'nmod']:
                    deprel = 'nmod'
                self.reattach(fixed_children[2], node.parent, deprel)
                self.reattach(node, fixed_children[2], 'case')
                self.reattach(fixed_children[0], fixed_children[2], 'det')
                self.reattach(fixed_children[1], fixed_children[2], 'amod')
                node.feats['ExtPos'] = ''
            elif self.is_adp_det_noun(node, fixed_children):
                deprel = 'obl' if node.udeprel in ['advmod', 'cc', 'mark', 'case'] else node.deprel
                if deprel == 'obl' and node.parent.upos in ['NOUN', 'PRON', 'PROPN'] and node.parent.udeprel in ['nsubj', 'obj', 'iobj', 'obl', 'vocative', 'dislocated', 'expl', 'nmod']:
                    deprel = 'nmod'
                self.reattach(fixed_children[1], node.parent, deprel)
                self.reattach(node, fixed_children[1], 'case')
                self.reattach(fixed_children[0], fixed_children[1], 'det')
                node.feats['ExtPos'] = ''
            elif self.is_adp_adj_noun(node, fixed_children):
                deprel = 'obl' if node.udeprel == 'advmod' else node.deprel
                if deprel == 'obl' and node.parent.upos in ['NOUN', 'PRON', 'PROPN'] and node.parent.udeprel in ['nsubj', 'obj', 'iobj', 'obl', 'vocative', 'dislocated', 'expl', 'nmod']:
                    deprel = 'nmod'
                self.reattach(fixed_children[1], node.parent, deprel)
                self.reattach(node, fixed_children[1], 'case')
                if fixed_children[0].form.lower() in ['todo', 'todos', 'toda', 'todas', 'ninguna', 'cualquier', 'una', 'tota', 'totes']:
                    fixed_children[0].upos = 'DET'
                    self.reattach(fixed_children[0], fixed_children[1], 'det')
                else:
                    fixed_children[0].upos = 'ADJ'
                    self.reattach(fixed_children[0], fixed_children[1], 'amod')
                node.feats['ExtPos'] = ''
            elif self.is_adp_noun_adj(node, fixed_children):
                deprel = 'obl' if node.udeprel == 'advmod' else node.deprel
                if deprel == 'obl' and node.parent.upos in ['NOUN', 'PRON', 'PROPN'] and node.parent.udeprel in ['nsubj', 'obj', 'iobj', 'obl', 'vocative', 'dislocated', 'expl', 'nmod']:
                    deprel = 'nmod'
                self.reattach(fixed_children[0], node.parent, deprel)
                self.reattach(node, fixed_children[0], 'case')
                fixed_children[1].upos = 'ADJ'
                self.reattach(fixed_children[1], fixed_children[0], 'amod')
                node.feats['ExtPos'] = ''
            elif self.is_adp_noun_adp(node, fixed_children) and node.parent.ord > node.ord:
                parent = node.parent.parent
                if parent:
                    deprel = node.parent.deprel
                    adp1 = node
                    noun1 = fixed_children[0]
                    adp2 = fixed_children[1]
                    noun2 = node.parent
                    self.reattach(noun1, parent, deprel)
                    self.reattach(adp1, noun1, 'case')
                    self.reattach(noun2, noun1, 'acl' if adp2.lemma == 'que' or noun2.upos == 'VERB' else 'nmod')
                    self.reattach(adp2, noun2, 'mark' if adp2.lemma == 'que' or noun2.upos == 'VERB' else 'case')
                    node.feats['ExtPos'] = ''
            elif self.is_adp_det_noun_adp(node, fixed_children) and node.parent.ord > node.ord:
                parent = node.parent.parent
                if parent:
                    deprel = node.parent.deprel
                    adp1 = node
                    det = fixed_children[0]
                    noun1 = fixed_children[1]
                    adp2 = fixed_children[2]
                    noun2 = node.parent
                    self.reattach(noun1, parent, deprel)
                    self.reattach(adp1, noun1, 'case')
                    self.reattach(det, noun1, 'det')
                    self.reattach(noun2, noun1, 'acl' if adp2.lemma == 'que' or noun2.upos == 'VERB' else 'nmod')
                    self.reattach(adp2, noun2, 'mark' if adp2.lemma == 'que' or noun2.upos == 'VERB' else 'case')
                    node.feats['ExtPos'] = ''
            elif self.is_adp_det_noun_cconj_adp_det_noun(node, fixed_children):
                deprel = 'obl' if node.udeprel in ['advmod', 'cc', 'mark', 'case'] else node.deprel
                if deprel == 'obl' and node.parent.upos in ['NOUN', 'PRON', 'PROPN'] and node.parent.udeprel in ['nsubj', 'obj', 'iobj', 'obl', 'vocative', 'dislocated', 'expl', 'nmod']:
                    deprel = 'nmod'
                head = fixed_children[1]
                self.reattach(head, node.parent, deprel)
                self.reattach(node, head, 'case')
                self.reattach(fixed_children[0], head, 'det')
                self.reattach(fixed_children[5], head, 'conj')
                self.reattach(fixed_children[2], fixed_children[5], 'cc')
                self.reattach(fixed_children[3], fixed_children[5], 'case')
                self.reattach(fixed_children[4], fixed_children[5], 'det')
                node.feats['ExtPos'] = ''
            elif self.is_adv_adp(node, fixed_children) and node.parent.ord > node.ord:
                parent = node.parent.parent
                if parent:
                    deprel = node.parent.deprel
                    # Exception: if deprel == 'nummod', we are modifying a quantity (acerca/alrededor/cerca/más/menos de/que NUM)
                    # and we do not want the approximating adverb to be promoted instead of the number.
                    if deprel != 'nummod':
                        adv = node
                        adp = fixed_children[0]
                        noun = node.parent
                        self.reattach(adv, parent, 'advmod' if deprel == 'obl' else deprel)
                        self.reattach(adp, noun, 'case')
                        self.reattach(noun, adv, 'obl')
                        node.feats['ExtPos'] = ''
            elif self.is_adv_adv(node, fixed_children):
                self.reattach(fixed_children[0], node, 'advmod')
                node.feats['ExtPos'] = ''
            elif self.is_det_x(node, fixed_children):
                deprel = 'advmod' if fixed_children[0].upos == 'ADV' else 'obl'
                if deprel == 'obl' and node.parent.upos in ['NOUN', 'PRON', 'PROPN'] and node.parent.udeprel in ['nsubj', 'obj', 'iobj', 'obl', 'vocative', 'dislocated', 'expl', 'nmod']:
                    deprel = 'nmod'
                self.reattach(fixed_children[0], node.parent, deprel)
                self.reattach(node, fixed_children[0], 'det')
                for c in node.children:
                    self.reattach(c, fixed_children[0], c.deprel)
                node.feats['ExtPos'] = ''
            elif self.is_noun_adp(node, fixed_children) and node.parent.ord > node.ord:
                parent = node.parent.parent
                if parent:
                    deprel = node.parent.deprel
                    noun1 = node
                    adp = fixed_children[0]
                    noun2 = node.parent
                    self.reattach(noun1, parent, 'obl' if deprel == 'advcl' else deprel)
                    self.reattach(adp, noun2, 'case')
                    self.reattach(noun2, noun1, 'acl' if noun2.upos == 'VERB' else 'nmod')
                    node.feats['ExtPos'] = ''
            elif self.is_noun_adp_noun(node, fixed_children):
                deprel = 'advmod' if fixed_children[0].upos == 'ADV' else 'obl'
                if deprel == 'obl' and node.parent.upos in ['NOUN', 'PRON', 'PROPN'] and node.parent.udeprel in ['nsubj', 'obj', 'iobj', 'obl', 'vocative', 'dislocated', 'expl', 'nmod']:
                    deprel = 'nmod'
                self.reattach(node, node.parent, deprel)
                self.reattach(fixed_children[1], node, 'nmod')
                self.reattach(fixed_children[0], fixed_children[1], 'case')
                node.feats['ExtPos'] = ''
            elif self.is_verb_adp(node, fixed_children):
                # Does the verb have another verb as its dependent? If so,
                # reattach the preposition as mark of that other verb.
                verbs_right = [x for x in node.children if x.udeprel != 'fixed' and (x.upos == 'VERB' or x.udeprel == 'xcomp') and x.ord > node.ord]
                if len(verbs_right) > 0:
                    self.reattach(fixed_children[0], verbs_right[0], 'mark')
                else:
                    self.reattach(fixed_children[0], node, 'xcomp')
                node.feats['ExtPos'] = ''

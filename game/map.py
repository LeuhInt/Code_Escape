import pygame
import pytmx

class Map:
    def __init__(self, file):
        pytmx.pytmx.types['offsetx'] = float
        pytmx.pytmx.types['offsety'] = float

        self.tmxdata = pytmx.load_pygame(file, pixelalpha=True)
        self.paredes = []

        self.objetos = {
            'player': (100, 100),
            'door': (0, 0),
            'computer': (0, 0),
            'note': (0, 0)
        }

        self._carregar_colisoes()
        self._carregar_posicoes_objetos()

    def _carregar_posicoes_objetos(self):
        for layer in self.tmxdata.visible_layers:
            if isinstance(layer, pytmx.TiledObjectGroup):
                for obj in layer:
                    if obj.name in self.objetos:
                        offset_x = int(getattr(layer, "offsetx", 0))
                        offset_y = int(getattr(layer, "offsety", 0))
                        self.objetos[obj.name] = (obj.x - offset_x, obj.y - offset_y)

    def _carregar_colisoes(self):
        self.paredes = []

        for layer in self.tmxdata.visible_layers:
            if isinstance(layer, pytmx.TiledObjectGroup):
                if layer.name and layer.name.lower() == "paredes":
                    for obj in layer:
                        offset_x = int(getattr(layer, "offsetx", 0))
                        offset_y = int(getattr(layer, "offsety", 0))
                        rect = pygame.Rect(obj.x + offset_x, obj.y + offset_y, obj.width, obj.height)
                        self.paredes.append(rect)

        for layer in self.tmxdata.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer):
                for x, y, gid in layer:
                    if gid == 0:
                        continue
                    props = self.tmxdata.get_tile_properties_by_gid(gid)
                    if props and 'colliders' in props:
                        for collider in props['colliders']:
                            pos_x = (x * self.tmxdata.tilewidth) + collider.x
                            pos_y = (y * self.tmxdata.tileheight) + collider.y

                            tile_image = self.tmxdata.get_tile_image_by_gid(gid)
                            if tile_image and tile_image.get_height() > self.tmxdata.tileheight:
                                pos_y -= (tile_image.get_height() - self.tmxdata.tileheight)

                            self.paredes.append(pygame.Rect(pos_x, pos_y, collider.width, collider.height))

    def desenhar(self, tela):
        tempo_atual = pygame.time.get_ticks()

        for layer in self.tmxdata.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer):
                for x, y, gid in layer:
                    if gid == 0:
                        continue

                    props = self.tmxdata.get_tile_properties_by_gid(gid)
                    tile_image = None

                    if props and 'frames' in props and len(props['frames']) > 0:
                        duracao_total = sum(f.duration for f in props['frames'])
                        if duracao_total > 0:
                            tempo_no_ciclo = tempo_atual % duracao_total
                            tempo_acumulado = 0
                            for frame in props['frames']:
                                tempo_acumulado += frame.duration
                                if tempo_no_ciclo < tempo_acumulado:
                                    tile_image = self.tmxdata.get_tile_image_by_gid(frame.gid)
                                    break

                    if tile_image is None:
                        tile_image = self.tmxdata.get_tile_image_by_gid(gid)

                    if tile_image:
                        offset_x = int(getattr(layer, "offsetx", 0))
                        offset_y = int(getattr(layer, "offsety", 0))

                        pos_x = (x * self.tmxdata.tilewidth) + offset_x

                        pos_y = (y * self.tmxdata.tileheight) + self.tmxdata.tileheight - tile_image.get_height() + offset_y
                        tela.blit(tile_image, (pos_x, pos_y))
from typing import List, Optional
from power_grid.simple_types import *
from power_grid.game_phases import *

class GameController:
    _isFirstTurn: bool
    _gamePhase: GamePhase
    _auction: AuctionPowerPlants
    _buyingResources: BuyingResources
    _buildingHouses: BuildingHouses
    _bureaucracy: Bureaucracy

    def __init__(self, auction: AuctionPowerPlants, buyingResources: BuyingResources, buildingHouses: BuildingHouses, bureaucracy: Bureaucracy):
        self._isFirstTurn = False
        self._gamePhase = GamePhase.DeterminePlayerOrder
        self._auction = auction
        self._buyingResources = buyingResources
        self._buildingHouses = buildingHouses
        self._bureaucracy = bureaucracy

    def _return_result(self, res: PhaseStatus | RequestError) -> Optional[RequestError]:
        return (res if isinstance(res, RequestError) else None)

    def selectPowerPlantToBid(self, player: PlayerColor, ppn: PowerPlantNumber, firstBid: int) -> Optional[RequestError]:
        return self._return_result(self._auction.selectPowerPlantToBid(player, ppn, firstBid))

    def doNotWantPowerPlant(self, player: PlayerColor) -> Optional[RequestError]:
        return self._return_result(self._auction.doNotWantPowerPlant(player))

    def bidForCurrentPowerPlant(self, player: PlayerColor) -> Optional[RequestError]:
        return self._return_result(self._auction.bidForCurrentPowerPlant(player))

    def doNotBidForCurrentPowerPlant(self, player: PlayerColor) -> Optional[RequestError]:
        return self._return_result(self._auction.doNotBidForCurrentPowerPlant(player))

    def removePowerPlant(self, selfplayer: PlayerColor, ppn: PowerPlantNumber, resources: List[Resource]) -> Optional[RequestError]:
        return self._return_result(self._auction.removePowerPlant(selfplayer, ppn, resources))

    def buyResources(self, player: PlayerColor, removedResources: List[Resource]) -> Optional[RequestError]:
        return self._return_result(self._buyingResources.buyResources(player, removedResources))

    def buyHouses(self, player: PlayerColor, townNames: List[str]) -> Optional[RequestError]:
        return self._return_result(self._buildingHouses.buyHouses(player, townNames))

    def usePowerPlants(self, player: PlayerColor, ppns: List[PowerPlantNumber], resourcesToBurn: List[Resource]) -> Optional[RequestError]:
        return self._return_result(self._bureaucracy.usePowerPlants(player, ppns, resourcesToBurn))
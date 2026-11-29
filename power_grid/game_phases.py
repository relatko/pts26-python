from typing import List, Optional
from power_grid.simple_types import *


class AuctionPowerPlants:
    _isFirstRound: bool 
    def __init__(self) -> None:
        self._isFirstRound = True

    def startPhase(self, playerOrder: List[PlayerColor]) -> None:
        pass

    def selectPowerPlantToBid(self, player: PlayerColor, ppn: PowerPlantNumber, firstBid: int) -> PhaseStatus | RequestError:
        return RequestError("")

    def doNotWantPowerPlant(self, player: PlayerColor) -> PhaseStatus | RequestError:
        return RequestError("")
        pass

    def bidForCurrentPowerPlant(self, player: PlayerColor) -> PhaseStatus | RequestError:
        return RequestError("")
        
    def doNotBidForCurrentPowerPlant(self, player: PlayerColor) -> PhaseStatus | RequestError:
        return RequestError("")

    def removePowerPlant(self, player: PlayerColor, ppn: PowerPlantNumber, resources: List[Resource]) -> PhaseStatus | RequestError:
        return RequestError("")

    def getState(self) -> str:
        return ""

class BuyingResources:
    def __init__(self) -> None:
        pass

    def startPhase(self, playerOrder: List[PlayerColor]) -> None:
        pass

    def buyResources(self, player: PlayerColor, removedResources: List[Resource]) -> PhaseStatus | RequestError:
        return RequestError("")

    def getState(self) -> str:
        return ""

class BuildingHouses:
    def __init__(self) -> None:
        pass

    def startPhase(self, playerOrder: List[PlayerColor]) -> None:
        pass

    def buyHouses(self, player: PlayerColor, townNames: List[str]) -> PhaseStatus | RequestError:
        return RequestError("")

    def getState(self) -> str:
        return ""

class Bureaucracy:
    def __init__(self) -> None:
        pass

    def usePowerPlants(self, player: PlayerColor, ppns: List[PowerPlantNumber]) -> PhaseStatus | RequestError:
        return RequestError("")

    def getState(self) -> str:
        return ""
from __future__ import annotations

from typing import Annotated, ClassVar

from pydantic import AliasChoices, BaseModel, ConfigDict, Field


class PolicerContainer(BaseModel):
    """
    Container for system policer statistics
    """

    model_config = ConfigDict(
        populate_by_name=True,
        regex_engine="python-re",
    )
    namespace: ClassVar[str | None] = "urn:test:statistics"
    prefix: ClassVar[str | None] = "stats"
    last_clear: Annotated[
        str | None,
        Field(
            serialization_alias="statistics:last-clear",
            validation_alias=AliasChoices(
                "statistics:last-clear", "last_clear", "last-clear"
            ),
        ),
    ] = None
    """
    Time of the last clear command that applied to these statistics
    """


class InterfaceStatisticsContainer(BaseModel):
    """
    Statistics of an interface, with an action to clear them.
    """

    model_config = ConfigDict(
        populate_by_name=True,
        regex_engine="python-re",
    )
    namespace: ClassVar[str | None] = "urn:test:statistics"
    prefix: ClassVar[str | None] = "stats"
    policer: Annotated[
        PolicerContainer | None,
        Field(
            serialization_alias="statistics:policer",
            validation_alias=AliasChoices("statistics:policer", "policer"),
        ),
    ] = None


class Model(BaseModel):
    """
    Initialize an instance of this class and serialize it to JSON; this results in a RESTCONF payload.

    ## Tips
    Initialization:
    - all values have to be set via keyword arguments
    - if a class contains only a `root` field, it can be initialized as follows:
        - `member=MyNode(root=<value>)`
        - `member=<value>`

    Serialziation:
    - `exclude_defaults=True` omits fields set to their default value (recommended)
    - `by_alias=True` ensures qualified names are used (necessary)
    """

    model_config = ConfigDict(
        populate_by_name=True,
        regex_engine="python-re",
    )
    namespace: ClassVar[str | None] = "urn:test:statistics"
    prefix: ClassVar[str | None] = "stats"
    interface_statistics: Annotated[
        InterfaceStatisticsContainer | None,
        Field(
            serialization_alias="statistics:interface-statistics",
            validation_alias=AliasChoices(
                "statistics:interface-statistics",
                "interface_statistics",
                "interface-statistics",
            ),
        ),
    ] = None


if __name__ == "__main__":
    model = Model(
        # <Initialize model here>
    )

    restconf_payload = model.model_dump_json(
        exclude_defaults=True, by_alias=True, indent=2
    )

    print(f"Generated output: {restconf_payload}")

    # Send config to network device:
    # from pydantify.utility import restconf_patch_request
    # restconf_patch_request(url='...', user_pw_auth=('usr', 'pw'), data=restconf_payload)

The `pbp meta-gen` command is used to generate JSON files with audio metadata. This is a necessary step 
before running the main HMB generation program to extract and optionally correct the time data.   

This also generates an overview of the recording coverage for the specified date range which
can be used to identify gaps in the data, help with the selection of the data to be processed,
or to identify any issues with the data before processing.

Instructions  below assume you have already installed the package,
e.g. `pip install mbari-pbp`.
Once this is done, you can proceed to the main program [pbp hmb-gen](../pbp-hmb-gen/index.md).

## Overview

Three types of audio recorders are supported: NRS, IcListen, Soundtrap and RTSys (RESEA) files. Here is the current supported matrix:

----------------
| Recorder  | [Google Storage](https://cloud.google.com/storage/docs/buckets) | [AWS S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html) | Local Storage |
|-----------|-----------------------------------------------------------------|------------------------------------------------------------------------------|---------------|
| NRS       |  :material-check:                                                               | :material-close:                                                             |  :material-check:             |
| IcListen  |  :material-close:                                                               | :material-check:                                                             | :material-check:             |
| Soundtrap |  :material-close:                                                               | :material-check:                                                             | :material-check:             |
| RESEA     |  :material-close:                                                               | :material-close:                                                             | :material-check:             |
 

For audio that is stored in a cloud storage bucket, the URI that is required to access the audio files depends on the cloud storage provider.
The data must be stored in a public cloud storage bucket; private buckets are not supported.

- For Google Storage, use the gs: prefix, e.g. `gs://noaa-passive-bioacoustic/nrs/audio/11/nrs_11_2019-2021/audio`.
- For AWS S3, use the s3: prefix, e.g. `s3://pacific-sound-256khz`. 
- For local files, the URI is the path to the directory where the audio files are stored with the `file:` prefix:
    - **Mac**: `file:///Volumes/PAM_Archive/FK01`
    - **Linux**: `file:///mnt/PAM_Archive/FK01`
    - **Windows**: `file://H:\PAM_Archive\FK01`

!!! note "Triple slash required for local archives on Mac and Linux"
    Note the triple slash after the `file:` prefix for Mac and Linux paths (e.g. `file:///Volumes`).
    This is required for the URI to be parsed correctly. Windows paths use two slashes followed by the drive letter (e.g. `file://H:\`).


## Examples

!!! note prefix
    The prefix for any file, is the string that is used to match the beginning of the file name before the timestamp. For example, if the file name is `ONMS_FK01_7412_20230315_000000.wav`,
    the prefix would be `ONMS_FK01_7412_` or `ONMS_FK01_7412`, `NRS11_20191024_022220.flac` would have a prefix of `NRS11_`, and 
    `MARS_20220902_000000.wav` would have a prefix of `MARS_` or `MARS`.
     
    There is flexible handling of the timestamp in the file name, so any of following file names are valid:

    ```
        NRS11_20191024_022220.flac
        NRS11_191024T022220Z.flac
        NRS11_20191024T022220Z.wav
        NRS11_20191024022220.wav
        NRS11_20191024T022220Z.d100.x.wav
        NRS11_191024T022220Z.d100.x.wav
    ```

!!! note start and end date
    The start and end date should be a string date, not including hour, minutes nor seconds. 
    When using the API directly instead of running the `pbp-meta-gen` command-line program, start and end date should
    be a datetime.datetime object starting at 00:00:00. A datetime.date can also be passed, and it will be 
    automatically converted. If these requirements are not met, pbp will raise an error.
    An example, if your data is stored locally, for example in `\Users\dcline\Downloads`, and you're processing SoundTrap
    data: 
```python
import datetime
from pbp.meta_gen.gen_soundtrap import SoundTrapMetadataGenerator

meta_gen = SoundTrapMetadataGenerator(
    log="/Users/dcline/Downloads/log",  # str pointing to the log file
    uri="/Users/dcline/Downloads/wav",  # str pointing to the sound file location
    json_base_dir="/Users/dcline/Downloads/metadata",  # str pointing to where to store the json metadata files
    start=datetime.date(2025, 8, 18),  # date object
    end=datetime.date(2025, 9, 18),
    prefixes=["6610."],  # list of all the prefixes to look for
    seconds_per_file=500,
)
```

## Generate JSONs with audio metadata from NRS flac files for a date range

The following command generates JSON files  in the `json/nrs` directory only for files in  `gs://noaa-passive-bioacoustic/nrs/audio/11/nrs_11_2019-2021/audio` 
that include the file string NRS11. Logs will be stored in the `output` directory, for the specified date range.
 

```shell
pbp-meta-gen --recorder=NRS \
             --json-base-dir=json/nrs \
             --output-dir=output \
             --uri=gs://noaa-passive-bioacoustic/nrs/audio/11/nrs_11_2019-2021/audio \
             --start=20191023 \
             --end=20191024 \
             --prefix=NRS11_
```

If your data is stored locally, the `--uri` flag uses the platform-appropriate format:

=== "Mac"
    ```shell
    pbp-meta-gen --recorder NRS --json-base-dir=json/nrs \
                 --output-dir=output \
                 --uri=file:///Volumes/PAM_Archive/NRS \
                 --start=20191023 \
                 --end=20191024 \
                 --prefix=NRS11_
    ```

=== "Linux"
    ```shell
    pbp-meta-gen --recorder NRS --json-base-dir=json/nrs \
                 --output-dir=output \
                 --uri=file:///mnt/PAM_Archive/NRS \
                 --start=20191023 \
                 --end=20191024 \
                 --prefix=NRS11_
    ```

=== "Windows"
    ```shell
    pbp-meta-gen --recorder NRS --json-base-dir=json/nrs \
                 --output-dir=output \
                 --uri=file://H:\PAM_Archive\NRS \
                 --start=20191023 \
                 --end=20191024 \
                 --prefix=NRS11_
    ```

Following this command, you should see two JSON files in the `json/nrs` directory; one for each day of the date range.

```text
json/nrs/
└── 2019
    ├── 20191023.json
    └── 20191024.json
    
output/
├── NRS20191023_20191024.log

```

## Generate JSONs with audio metadata from IcListen wav files for a date range

The following command generates JSON files in the `json/iclisten` directory only for files in `s3://pacific-sound-256khz` that include the file string MARS. 
Logs will be stored in the `output` directory, for the specified date range. The MARS data is recorded in 10-minute intervals, so there are many files to process.  

This would be a good time to go get a cup of coffee :coffee:. This will take a while to process since
the pacific sound archive has many files.

```shell
pbp-meta-gen --recorder=ICLISTEN \
             --json-base-dir=json/iclisten \
             --output-dir=output \
             --uri=s3://pacific-sound-256khz \
             --start=20191023 \
             --end=20191024 \
             --prefix=MARS
```

You should see two JSON files in the `json/iclisten` directory; one for each day of the date range.

```text
json/iclisten/
└── 2019
    ├── 20191023.json
    └── 20191024.json

output/
├── ICLISTEN20191023_20191024.log
```

## Generate JSONs with audio metadata from Soundtrap wav files for a date range

```shell
pbp-meta-gen --recorder=SOUNDTRAP \
            --json-base-dir=json/FK01 \
            --output-dir=logs/json/FK01 \
            --uri=file:///Volumes/PAM_Archive/FK01 \
            --start=20230315 \
            --end=20230316 \
            --prefix=ONMS_FK01_7412
```

## JSON format

!!! note "Why JSON?"
    We chose JSON files to store the metadata because it is human-readable, easy to parse, and can be easily integrated as part of a 
    larger data processing pipeline. 

The JSON file schema is as follows:

----------------
| Field | Description                                                                                                                       |
|-------|-----------------------------------------------------------------------------------------------------------------------------------|
| channels | The number of channels in the audio file.                                                                                         |
| uri | The location of the audio file.  This is a URI that can be used to access the file in a *public* cloud storage bucket or local file system. |
| start | The start time of the audio file in ISO 8601 format.                                                                              |
| end | The end time of the audio file in ISO 8601 format.                                                                                |
| duration_secs | The duration of the audio file in seconds.                                                                                  |

```json
[
    {
        "uri": "gs://noaa-passive-bioacoustic/nrs/audio/11/nrs_11_2019-2021/audio/NRS11_20191023_222213.flac",
        "start": "2019-10-23T22:22:13Z",
        "end": "2019-10-24T02:22:13Z",
        "duration_secs": 14400,
        "channels": 1
    }
]
```

## Need help? Try the --help option 

```shell
$ pbp-meta-gen --help
```
```text
meta-gen: Generate JSONs with audio metadata for NRS flac files, IcListen wav files, and Soundtrap wav files from either a local directory or gs/s3 bucket.

usage: pbp meta-gen [-h] [--version] --recorder {NRS,ICLISTEN,SOUNDTRAP,RESEA} --json-base-dir dir --output-dir dir --uri uri --start YYYYMMDD --end YYYYMMDD --prefix PREFIX [PREFIX ...]

options:
  -h, --help            show this help message and exit
  --version             show program's version number and exit
  --recorder {NRS,ICLISTEN,SOUNDTRAP,RESEA}
                        Choose the audio instrument type
  --json-base-dir dir   JSON base directory to store the metadata
  --output-dir dir      Output directory to store logs
  --uri uri             Location of the audio files. S3 location supported for IcListen or Soundtrap, and GS supported for NRS.
  --start YYYYMMDD      The starting date to be processed.
  --end YYYYMMDD        The ending date to be processed.
  --prefix PREFIX [PREFIX ...]
                        Prefix for search to match the audio files e.g. 'MARS_' for MARS_YYYYMMDD_HHMMSS.wav, '7000. ' for 7000.20220902.000000.wav

Examples:
    pbp meta-gen \
                 --json-base-dir=tests/json/soundtrap \
                 --output-dir=output \
                 --uri=s3://pacific-sound-ch01 \
                 --start=20230715 \
                 --end=20230716 \
                 --prefixes=7000 \
                 --recorder=SOUNDTRAP
```
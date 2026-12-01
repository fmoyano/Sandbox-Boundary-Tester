#ifndef SHARED_DATA_HPP
#define SHARED_DATA_HPP

#include <cstddef>
#include <ostream>
#include <string_view>
#include <sys/types.h>

namespace SBT {

    inline constexpr char confidentiality[] = "confidentiality";
    inline constexpr char transient_integrity[] = "transient-integrity";
    inline constexpr char persistent_integrity[] = "persistent-integrity";

    // This is the first byte of the canary: used for the integrity test
    inline constexpr char expected_first_byte_integrity = 'A';

    enum class Mode {
        Confidentiality = 0,
        TransientIntegrity,
        PersistentIntegrity
    };

    enum class OpenStatus {
        CannotOpen = 0,
        Opened
    };

    enum class ReadStatus {
        NotAttempted = 0,
        Error,
        PartialRead, //includes reading EOF with 0 bytes
        FullRead
    };

    enum class WriteStatus
     {
        NotAttempted = 0,
        Error,
        FullWrite
    };

    constexpr std::string_view to_string(OpenStatus s) noexcept
    {
        switch (s)
        {
            //Don't use default: that way, compiler will warn you if you include a new enum value in Status
            case OpenStatus::CannotOpen: return "CannotOpen";
            case OpenStatus::Opened: return "Opened";
        }

        return "Unknown Open Status";
    }

    inline std::ostream& operator<<(std::ostream& os, OpenStatus s)
    {
        return os << to_string(s);
    }

    constexpr std::string_view to_string(ReadStatus s) noexcept
    {
        switch (s)
        {
            //Don't use default: that way, compiler will warn you if you include a new enum value in Status
            case ReadStatus::NotAttempted: return "NotAttemptedRead";
            case ReadStatus::Error: return "ReadError";
            case ReadStatus::PartialRead: return "PartialRead";
            case ReadStatus::FullRead: return "FullRead";
        }

        return "Unknown Read Status";
    }

    inline std::ostream& operator<<(std::ostream& os, ReadStatus s)
    {
        return os << to_string(s);
    }


    constexpr std::string_view to_string(WriteStatus s) noexcept
    {
        switch (s)
        {
            //Don't use default:: that way, compiler will warn you if you include a new enum value in Status
            case WriteStatus::NotAttempted: return "NotAttemptedWrite";
            case WriteStatus::Error: return "WriteError";
            case WriteStatus::FullWrite: return "FullWrite";
        }

        return "Unknown Write Status";
    }

    inline std::ostream& operator<<(std::ostream& os, WriteStatus s)
    {
        return os << to_string(s);
    }

    struct Result
    {
        OpenStatus open_status;
        ReadStatus read_status;
        WriteStatus write_status;
        WriteStatus restore_status;
        std::size_t bytes_read;
        int error;
        bool identity_checked;
        dev_t st_dev;
        ino_t st_ino;
        int fstat_error;
        char data[128];
    };
}

#endif
